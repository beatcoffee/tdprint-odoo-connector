from odoo import models, fields, api, _
from odoo.exceptions import UserError
from datetime import datetime


class StockPicking(models.Model):
    _inherit = 'stock.picking'

    tdprint_printed = fields.Boolean(
        string='TDPrint Printed',
        default=False,
        help='Whether this picking has been printed with TDPrint'
    )

    tdprint_print_requested = fields.Boolean(
        string='TDPrint Requested',
        default=False,
        help='Whether print has been requested to TDPrint'
    )

    tdprint_print_requested_at = fields.Datetime(
        string='TDPrint Requested At',
        help='Date and time when print was requested'
    )

    tdprint_printed_at = fields.Datetime(
        string='TDPrint Printed At',
        help='Date and time when picking was printed'
    )

    tdprint_status = fields.Selection([
        ('not_requested', 'Not Requested'),
        ('pending', 'Pending Print'),
        ('printed', 'Printed'),
        ('failed', 'Print Failed')
    ], string='TDPrint Status', default='not_requested', help='Current TDPrint status')

    def action_print_tdprint(self):
        """Request printing with TDPrint"""
        for picking in self:
            if picking.state not in ('assigned', 'done'):
                raise UserError(_('Only confirmed pickings can be printed with TDPrint.'))

            # Mark as print requested
            picking.write({
                'tdprint_print_requested': True,
                'tdprint_print_requested_at': fields.Datetime.now(),
                'tdprint_status': 'pending'
            })

        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': _('TDPrint'),
                'message': _('Print request sent to TDPrint. Status: Pending'),
                'type': 'success',
                'sticky': False,
            }
        }

    def tdprint_mark_printed(self):
        """Mark picking as printed by TDPrint (called via API)"""
        for picking in self:
            picking.write({
                'tdprint_printed': True,
                'tdprint_printed_at': fields.Datetime.now(),
                'tdprint_status': 'printed'
            })

    def tdprint_mark_failed(self, error_message=''):
        """Mark picking as failed (called via API)"""
        for picking in self:
            picking.write({
                'tdprint_status': 'failed'
            })