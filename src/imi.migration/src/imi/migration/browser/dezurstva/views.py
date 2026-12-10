# -*- coding: utf-8 -*-
"""Dežurstva browser views."""
from Products.Five.browser.pagetemplatefile import ViewPageTemplateFile

from .duty_compat import DutyChangeRequestView as BaseDutyChangeRequestView
from .public_fixes import DutyPublicView as BaseDutyPublicView
from .staff_import import StaffImportView as BaseStaffImportView


class DutyPublicView(BaseDutyPublicView):
    template = ViewPageTemplateFile('dezurstva_public.pt')


class StaffImportView(BaseStaffImportView):
    template = ViewPageTemplateFile('staff_import.pt')


class DutyChangeRequestView(BaseDutyChangeRequestView):
    pass
