# Copyright 2026 - TODAY, Cristiano Mafra Junior <cristiano.mafra@escodoo.com.br>
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo.tests import TransactionCase
from odoo.tools import float_compare


class TestIrpjWhBaseAkler(TransactionCase):
    def _compute_taxes_kwargs(self, **overrides):
        kwargs = {
            "company": self.env.ref("l10n_br_base.empresa_lucro_presumido"),
            "partner": self.env.ref("l10n_br_base.res_partner_cliente5_pe"),
            "product": self.env.ref("product.product_product_12"),
            "price_unit": 134750.00,
            "quantity": 1.00,
            "uom_id": self.env.ref("uom.product_uom_unit"),
            "fiscal_price": 134750.00,
            "fiscal_quantity": 1.00,
            "uot_id": self.env.ref("uom.product_uom_unit"),
            "discount_value": 179.67,
            "insurance_value": 0.00,
            "other_value": 0.00,
            "freight_value": 0.00,
            "cfop": None,
            "operation_line": False,
        }
        kwargs.update(overrides)
        return kwargs

    def test_discount_removed_from_base_by_default(self):
        """Without the company flag, the discount keeps reducing the IRPJ WH
        base, as in the generic l10n_br_fiscal behavior."""
        company = self.env.ref("l10n_br_base.empresa_lucro_presumido")
        self.assertFalse(company.l10n_br_irpj_wh_base_full_value)

        kwargs = self._compute_taxes_kwargs()
        currency = kwargs["company"].currency_id
        tax = self.env.ref("l10n_br_fiscal.tax_irpj_wh_1")

        result = tax.compute_taxes(**kwargs)["taxes"]["irpj_wh"]

        self.assertEqual(
            float_compare(
                result["base"], 134570.33, precision_rounding=currency.rounding
            ),
            0,
        )

    def test_discount_ignored_when_akler_flag_enabled(self):
        """With the company flag enabled, the discount must not reduce the
        IRPJ WH (IRRF) base: it stays at the full invoiced value."""
        company = self.env.ref("l10n_br_base.empresa_lucro_presumido")
        company.l10n_br_irpj_wh_base_full_value = True

        kwargs = self._compute_taxes_kwargs(company=company)
        currency = company.currency_id
        tax = self.env.ref("l10n_br_fiscal.tax_irpj_wh_1")

        result = tax.compute_taxes(**kwargs)["taxes"]["irpj_wh"]

        self.assertEqual(
            float_compare(
                result["base"], 134750.00, precision_rounding=currency.rounding
            ),
            0,
        )
        self.assertEqual(
            float_compare(
                result["tax_value"], 2021.25, precision_rounding=currency.rounding
            ),
            0,
        )

    def test_other_tax_domains_unaffected_by_flag(self):
        """The flag must only change the IRPJ WH base, not other taxes that
        also receive ``discount_value`` (e.g. ICMS)."""
        company = self.env.ref("l10n_br_base.empresa_lucro_presumido")
        company.l10n_br_irpj_wh_base_full_value = True

        kwargs = self._compute_taxes_kwargs(
            company=company,
            cfop=self.env.ref("l10n_br_fiscal.cfop_6101"),
            operation_line=self.env.ref("l10n_br_fiscal.fo_venda_venda"),
        )
        currency = company.currency_id
        icms_tax = self.env.ref("l10n_br_fiscal.tax_icms_7")

        result = icms_tax.compute_taxes(**kwargs)["taxes"]["icms"]

        self.assertEqual(
            float_compare(
                result["base"], 134570.33, precision_rounding=currency.rounding
            ),
            0,
        )
