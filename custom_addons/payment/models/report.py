from odoo import models, fields


class PaymentReport(models.Model):
    _name = 'payment.report'
    _description = 'Payment Report'

    title = fields.Char(
        string='Report Title'
    )

    total = fields.Float(
        string='Total Amount'
    )
