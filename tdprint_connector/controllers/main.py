import json
import logging
from datetime import datetime

from odoo import http, fields
from odoo.http import request, Response

_logger = logging.getLogger(__name__)


class TDPrintController(http.Controller):

    def _authenticate_api(self):
        """API authentication check - requires valid X-API-Key header"""
        api_key = request.httprequest.headers.get('X-API-Key')
        if not api_key:
            return False

        # Get active configuration and validate API key
        config = request.env['tdprint.config'].sudo().get_active_config()
        if not config.api_key:
            # No API key configured - reject all requests
            return False

        if config.api_key == api_key:
            return True

        # Invalid API key
        return False

    def _json_response(self, data, status=200):
        """Helper to return JSON responses"""
        return Response(
            json.dumps(data, default=str),
            content_type='application/json',
            status=status
        )

    @http.route('/tdprint/api/pickings', auth='none', methods=['GET'], csrf=False)
    def get_pending_pickings(self, **kwargs):
        """Get pickings pending for TDPrint"""
        if not self._authenticate_api():
            return self._json_response({'error': 'Authentication required'}, 401)

        try:
            # Get pickings with pending TDPrint status
            pickings = request.env['stock.picking'].sudo().search([
                ('tdprint_status', '=', 'pending'),
                ('state', 'in', ['assigned', 'done'])
            ])

            result = []
            for picking in pickings:
                picking_data = {
                    'id': picking.id,
                    'name': picking.name,
                    'partner_name': picking.partner_id.name if picking.partner_id else '',
                    'origin': picking.origin or '',
                    'state': picking.state,
                    'tdprint_print_requested_at': picking.tdprint_print_requested_at,
                    'move_lines': []
                }

                # Add move lines
                for move in picking.move_ids_without_package:
                    move_data = {
                        'product_name': move.product_id.display_name,
                        'product_code': move.product_id.default_code or '',
                        'quantity': move.product_uom_qty,
                        'quantity_done': move.quantity,
                        'uom': move.product_uom.name,
                        'lot_ids': []
                    }

                    # Add lot/serial numbers
                    for move_line in move.move_line_ids:
                        if move_line.lot_id:
                            move_data['lot_ids'].append({
                                'lot_name': move_line.lot_id.name,
                                'expiration_date': move_line.lot_id.expiration_date
                            })

                    picking_data['move_lines'].append(move_data)

                result.append(picking_data)

            return self._json_response({
                'success': True,
                'pickings': result,
                'count': len(result)
            })

        except Exception as e:
            _logger.error(f"Error fetching pending pickings: {e}")
            return self._json_response({'error': 'Internal server error'}, 500)

    @http.route('/tdprint/api/products', auth='none', methods=['GET'], csrf=False)
    def get_products(self, **kwargs):
        """Get products for TDPrint"""
        if not self._authenticate_api():
            return self._json_response({'error': 'Authentication required'}, 401)

        try:
            limit = int(kwargs.get('limit', 100))
            offset = int(kwargs.get('offset', 0))

            products = request.env['product.template'].sudo().search([
                ('sale_ok', '=', True)
            ], limit=limit, offset=offset)

            result = []
            for product in products:
                product_data = {
                    'id': product.id,
                    'name': product.name,
                    'default_code': product.default_code or '',
                    'barcode': product.barcode or '',
                    'tdprint_label_template': product.tdprint_label_template or '',
                    'tdprint_auto_print_enabled': product.tdprint_auto_print_enabled,
                    'uom_name': product.uom_id.name
                }
                result.append(product_data)

            return self._json_response({
                'success': True,
                'products': result,
                'count': len(result),
                'limit': limit,
                'offset': offset
            })

        except Exception as e:
            _logger.error(f"Error fetching products: {e}")
            return self._json_response({'error': 'Internal server error'}, 500)

    @http.route('/tdprint/api/pickings/<int:picking_id>/done', auth='none', methods=['POST'], csrf=False)
    def mark_picking_printed(self, picking_id, **kwargs):
        """Mark picking as printed"""
        if not self._authenticate_api():
            return self._json_response({'error': 'Authentication required'}, 401)

        try:
            picking = request.env['stock.picking'].sudo().browse(picking_id)
            if not picking.exists():
                return self._json_response({'error': 'Picking not found'}, 404)

            picking.tdprint_mark_printed()

            return self._json_response({
                'success': True,
                'message': f'Picking {picking.name} marked as printed'
            })

        except Exception as e:
            _logger.error(f"Error marking picking as printed: {e}")
            return self._json_response({'error': 'Internal server error'}, 500)

    @http.route('/tdprint/api/pickings/<int:picking_id>/failed', auth='none', methods=['POST'], csrf=False)
    def mark_picking_failed(self, picking_id, **kwargs):
        """Mark picking print as failed"""
        if not self._authenticate_api():
            return self._json_response({'error': 'Authentication required'}, 401)

        try:
            picking = request.env['stock.picking'].sudo().browse(picking_id)
            if not picking.exists():
                return self._json_response({'error': 'Picking not found'}, 404)

            error_message = kwargs.get('error_message', '')
            picking.tdprint_mark_failed(error_message)

            return self._json_response({
                'success': True,
                'message': f'Picking {picking.name} marked as failed'
            })

        except Exception as e:
            _logger.error(f"Error marking picking as failed: {e}")
            return self._json_response({'error': 'Internal server error'}, 500)

    @http.route('/tdprint/api/status', auth='none', methods=['GET'], csrf=False)
    def get_status(self, **kwargs):
        """Get TDPrint connector status"""
        try:
            config = request.env['tdprint.config'].sudo().get_active_config()

            return self._json_response({
                'success': True,
                'status': 'active',
                'version': '18.0.1.0.0',
                'endpoint': config.endpoint_url,
                'connection_status': config.connection_status
            })

        except Exception as e:
            _logger.error(f"Error getting status: {e}")
            return self._json_response({'error': 'Internal server error'}, 500)