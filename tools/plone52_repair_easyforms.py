# -*- coding: utf-8 -*-
"""Repair existing EasyForm confirmation rich text without reimporting forms."""
import transaction
from plone.app.textfield.value import RichTextValue
from zope.component.hooks import setSite

for site_id, form_id in (('dezurstva', 'spremeni-dezurstvo'),
                         ('nadomescanja', 'sprememba-nadomescanja')):
    site = app[site_id]
    setSite(site)
    form = site[form_id]
    for name in ('thanksPrologue', 'thanksEpilogue'):
        value = getattr(form, name, None)
        if isinstance(value, str):
            setattr(form, name, RichTextValue(raw=value, mimeType='text/html',
                                             outputMimeType='text/x-html-safe'))
            print('Repaired %s/%s: %s' % (site_id, form_id, name))
    print('%s/%s owner: %r' % (site_id, form_id, form.getOwner()))
setSite(None)
transaction.commit()
