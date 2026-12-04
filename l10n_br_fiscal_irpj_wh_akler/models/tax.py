# Copyright 2026 - TODAY, Cristiano Mafra Junior <cristiano.mafra@escodoo.com.br>
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import api, models

from odoo.addons.l10n_br_fiscal.constants.fiscal import TAX_DOMAIN_IRPJ_WH


class Tax(models.Model):
    _inherit = "l10n_br_fiscal.tax"

    @api.model
    def _compute_tax_base(self, tax, tax_dict, **kwargs):
        company = kwargs.get("company", tax.env.company)
        if (
            tax.tax_domain == TAX_DOMAIN_IRPJ_WH
            and company.l10n_br_irpj_wh_base_full_value
        ):
            kwargs["discount_value"] = 0.00
        return super()._compute_tax_base(tax, tax_dict, **kwargs)
