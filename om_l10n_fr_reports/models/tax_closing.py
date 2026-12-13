from odoo import models
from odoo.exceptions import UserError
from .report_ca3 import _Ca3Evaluator


class AccountTaxClosingWizard(models.TransientModel):
    _inherit = 'account.tax.closing.wizard'

    def _om_uses_fiscal_rounding(self):
        self.ensure_one()
        return (
            self.company_id.account_fiscal_country_id.code == 'FR'
            and not self.company_id.parent_id
            and not self.company_id.child_ids
        ) or super()._om_uses_fiscal_rounding()

    def _om_rounded_tax_balance(self, net, carried):
        self.ensure_one()
        if (self.company_id.account_fiscal_country_id.code != 'FR'
                or self.company_id.parent_id or self.company_id.child_ids):
            return super()._om_rounded_tax_balance(net, carried)
        report = self.env.ref('l10n_fr_account.tax_report')
        self.env.flush_all()
        options = {
            'date_from': self.date_from, 'date_to': self.date_to,
            'target_move': 'posted', 'used_context': {'company_id': self.company_id.id},
        }
        env = self.with_company(self.company_id).env
        evaluator = _Ca3Evaluator(env, report, options, carried_credit=carried)
        def box(code):
            return evaluator._term(report.id, code, 'balance') or 0.0

        currency = self.company_id.currency_id
        if currency.compare_amounts(box('box_22'), carried):
            raise UserError(self.env._('The CA3 carryover differs from the accounting credit. Review the previous return first.'))
        credit, refund, aa = (box(code) for code in ('box_25', 'box_26_external', 'box_AA'))
        if (any(currency.compare_amounts(value, 0) < 0 for value in (credit, refund, aa))
                or currency.compare_amounts(refund + aa, credit) > 0):
            raise UserError(self.env._('CA3: boxes 26 and AA must be non-negative and their sum cannot exceed box 25.'))
        if any(not currency.is_zero(box(code)) for code in ('box_26_external', 'box_AA')):
            raise UserError(self.env._('Review the refund or credit allocation before closing the CA3.'))
        # The CA3 applies fiscal rounding to its individual boxes. Accounting
        # amounts are rounded per transaction and need not match unrounded CA3 formulas.
        return currency.round(box('box_27') - box('box_32'))
