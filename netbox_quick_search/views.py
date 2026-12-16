from urllib.parse import urlencode

from django.http import Http404, HttpResponseForbidden, QueryDict
from django.shortcuts import render
from django.urls import reverse
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_GET
from dcim.filtersets import DeviceFilterSet
from dcim.models import Device, Site
from ipam.filtersets import IPAddressFilterSet, PrefixFilterSet
from ipam.models import IPAddress, Prefix, VRF

from .query import MAX_QUERY_LENGTH, MIN_QUERY_LENGTH, RESULT_LIMIT, prefix_grid_url, search_params

SPECS = {
    "ip": (IPAddress, IPAddressFilterSet, "ipam:ipaddress_list", ("IP address", "DNS name", "VRF", "Status", "Description")),
    "prefix": (Prefix, PrefixFilterSet, "ipam:prefix_list", ("Prefix", "VRF", "Status", "Description", "Grille IP")),
    "device": (Device, DeviceFilterSet, "dcim:device_list", ("Device", "Site", "Serial", "Status", "Description")),
}


def permitted_names(model, ids, user):
    ids = {pk for pk in ids if pk is not None}
    if not ids:
        return {}
    return dict(model.objects.restrict(user, "view").filter(pk__in=ids).values_list("pk", "name"))


def result_rows(kind, objects, user):
    if kind in ("ip", "prefix"):
        names = permitted_names(VRF, (obj.vrf_id for obj in objects), user)
    else:
        names = permitted_names(Site, (obj.site_id for obj in objects), user)

    for obj in objects:
        status = obj.get_status_display()
        if kind in ("ip", "prefix"):
            vrf = names.get(obj.vrf_id, "Restricted") if obj.vrf_id else "Global"
            if kind == "ip":
                cells = [obj.dns_name, vrf, status, obj.description]
                label = str(obj.address)
            else:
                cells = [vrf, status, obj.description]
                label = str(obj.prefix)
        else:
            cells = [names.get(obj.site_id, "Restricted"), obj.serial, status, obj.description]
            label = obj.name or str(obj.pk)
        row = {"url": obj.get_absolute_url(), "label": label, "cells": cells}
        if kind == "prefix":
            row["grid_url"] = prefix_grid_url(obj.pk)
        yield row


@never_cache
@require_GET
def search(request, kind):
    if kind not in SPECS:
        raise Http404
    model, filterset, list_view, headers = SPECS[kind]
    permission = f"{model._meta.app_label}.view_{model._meta.model_name}"
    if not request.user.is_authenticated or not request.user.has_perm(permission):
        return HttpResponseForbidden("Permission denied")

    query = request.GET.get("q", "").strip()
    context = {"headers": headers, "limit": RESULT_LIMIT}
    if len(query) < MIN_QUERY_LENGTH or len(query) > MAX_QUERY_LENGTH:
        context["message"] = f"Enter {MIN_QUERY_LENGTH}-{MAX_QUERY_LENGTH} characters."
    else:
        params = search_params(kind, query)
        queryset = model.objects.restrict(request.user, "view")
        filtered = filterset(data=QueryDict(urlencode(params)), queryset=queryset, request=request)
        if not filtered.is_valid():
            context["message"] = "Invalid search."
        else:
            objects = list(filtered.qs[:RESULT_LIMIT + 1])
            context.update(
                rows=list(result_rows(kind, objects[:RESULT_LIMIT], request.user)),
                has_more=len(objects) > RESULT_LIMIT,
                list_url=f"{reverse(list_view)}?{urlencode(params)}",
            )
    template = "results.html" if request.headers.get("HX-Request") == "true" else "standalone.html"
    return render(request, f"netbox_quick_search/{template}", context)
