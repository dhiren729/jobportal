from django.test import TestCase

from .forms import CompanyForm


class CompanyFormTests(TestCase):
    def test_owner_is_not_editable_by_recruiters(self):
        self.assertNotIn("owner", CompanyForm().fields)
