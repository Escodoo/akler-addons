# Copyright 2026 - TODAY, Cristiano Mafra Junior <cristiano.mafra@escodoo.com.br>
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import fields, models


class ResCompany(models.Model):
    _inherit = "res.company"

    l10n_br_irpj_wh_base_full_value = fields.Boolean(
        string="IRPJ WH Base Without Discount",
        help="When enabled, the unconditional discount (desconto incondicional) "
        "is not deducted from the IRPJ WH (IRRF) tax base, so the withholding "
        "is calculated over the full invoiced value instead of the net value.",
    )
