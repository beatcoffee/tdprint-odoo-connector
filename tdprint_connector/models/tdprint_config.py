from odoo import models, fields, api, _
from odoo.exceptions import ValidationError


class TDPrintConfig(models.Model):
    _name = 'tdprint.config'
    _description = 'TDPrint Configuration'
    _rec_name = 'name'

    name = fields.Char(
        string='Configuration Name',
        required=True,
        default='Default TDPrint Config'
    )

    api_key = fields.Char(
        string='API Key',
        help='API key for TDPrint authentication'
    )

    endpoint_url = fields.Char(
        string='Endpoint URL',
        default='http://localhost:8080',
        help='TDPrint local endpoint URL'
    )

    is_active = fields.Boolean(
        string='Active',
        default=True,
        help='Whether this configuration is active'
    )

    connection_timeout = fields.Integer(
        string='Connection Timeout (seconds)',
        default=30,
        help='Connection timeout for TDPrint API calls'
    )

    auto_print_enabled = fields.Boolean(
        string='Auto Print Enabled',
        default=False,
        help='Enable automatic printing for new pickings'
    )

    last_connection_test = fields.Datetime(
        string='Last Connection Test',
        help='Last time connection was tested'
    )

    connection_status = fields.Selection([
        ('unknown', 'Unknown'),
        ('connected', 'Connected'),
        ('disconnected', 'Disconnected'),
        ('error', 'Connection Error')
    ], string='Connection Status', default='unknown')

    @api.constrains('endpoint_url')
    def _check_endpoint_url(self):
        for record in self:
            if record.endpoint_url and not record.endpoint_url.startswith(('http://', 'https://')):
                raise ValidationError(_('Endpoint URL must start with http:// or https://'))

    @api.model
    def get_active_config(self):
        """Get the currently active TDPrint configuration"""
        config = self.search([('is_active', '=', True)], limit=1)
        if not config:
            # Create default config if none exists
            config = self.create({
                'name': 'Default TDPrint Config',
                'is_active': True
            })
        return config

    def test_connection(self):
        """Test connection to TDPrint"""
        self.ensure_one()
        # This method will be implemented when the API is ready
        self.write({
            'last_connection_test': fields.Datetime.now(),
            'connection_status': 'unknown'
        })
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': _('TDPrint Connection'),
                'message': _('Connection test queued. Check status later.'),
                'type': 'info',
                'sticky': False,
            }
        }