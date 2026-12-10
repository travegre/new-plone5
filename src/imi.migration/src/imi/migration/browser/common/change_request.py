# -*- coding: utf-8 -*-
"""Shared public wrapper for database-backed EasyForms."""
from Products.Five import BrowserView
from Products.Five.browser.pagetemplatefile import ViewPageTemplateFile
from plone import api
from urllib.parse import urlencode


class ChangeRequestView(BrowserView):
    template = ViewPageTemplateFile('change_request.pt')

    def portal_url(self):
        return api.portal.get().absolute_url()

    def back_url(self):
        datum = self.request.form.get('datum')
        return self.portal_url() + '/' + self.public_view + (
            '?' + urlencode({'datum': datum}) if datum else '')

    def __call__(self):
        portal = api.portal.get()
        form = portal.get(self.form_id)
        if form is None:
            self.request.response.setStatus(404)
            return u'Obrazec %s ne obstaja.' % self.form_title
        from collective.easyform.browser.view import EasyFormFormEmbedded
        proxy_url = self.portal_url() + '/' + self.request_view

        class PublicEasyForm(EasyFormFormEmbedded):
            def action(inner_self):
                datum = inner_self.request.form.get('datum')
                return proxy_url + ('?' + urlencode({'datum': datum}) if datum else '')

        embedded = PublicEasyForm(form, self.request)
        embedded.update()
        self.form_html = embedded.render()
        return self.template()

    def rendered_form(self):
        return self.form_html
