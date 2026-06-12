# TDPrint Connector for Odoo

**Professional industrial label printing integration for Odoo + TDPrint for macOS**

[![Odoo 18.0](https://img.shields.io/badge/Odoo-18.0-blue)](https://www.odoo.com/)
[![License: LGPL v3](https://img.shields.io/badge/License-LGPL%20v3-blue.svg)](https://www.gnu.org/licenses/lgpl-3.0)
[![TDPrint](https://img.shields.io/badge/TDPrint-Compatible-green)](https://tdprint.app)

## Overview

TDPrint Connector enables seamless integration between Odoo business data and TDPrint for macOS, providing professional industrial label printing capabilities for warehouses using Brother TD-4550DNWB printers.

## Features

✅ **Print with TDPrint Button** - Direct printing from delivery orders  
✅ **Status Tracking** - Real-time print status in Odoo (Pending/Printed/Failed)  
✅ **Product Templates** - Configure label templates per product  
✅ **Batch Printing** - Process multiple delivery orders  
✅ **API Integration** - REST endpoints for TDPrint macOS communication  
✅ **Easy Configuration** - Simple setup in Inventory → TDPrint  

## Requirements

### Software
- **Odoo 18.0+** (Community or Enterprise)
- **TDPrint for macOS** ([download](https://tdprint.app))
- **Brother TD-4550DNWB** industrial printer

### System
- macOS (for TDPrint app)
- Local network connectivity between Odoo server and Mac

## Installation

### From Odoo Apps Store
1. Go to **Apps** in your Odoo instance
2. Search for **"TDPrint Connector"**
3. Click **Install**

### Manual Installation
1. Download this repository
2. Copy `tdprint_connector/` to your Odoo addons directory
3. Restart Odoo server
4. Go to **Apps → Update Apps List**
5. Search for **"TDPrint Connector"** and install

## Quick Setup

### 1. Install TDPrint for macOS
- Download from [tdprint.app](https://tdprint.app)
- Connect your Brother TD-4550DNWB printer
- Open TDPrint → **Preferences** → **API** → **Enable API**
- Note the API endpoint and key

### 2. Configure Odoo
- Go to **Inventory → TDPrint → Configuration**
- Create new configuration:
  - **API Endpoint**: `http://YOUR-MAC-IP:8080` 
  - **API Key**: Copy from TDPrint Preferences
  - Click **Test Connection**

### 3. Start Printing
- Go to **Inventory → Delivery Orders**
- Open any confirmed delivery
- Click **Print with TDPrint** button
- Status will update automatically

## Usage

### Delivery Orders
- **Print Button**: Available on confirmed deliveries
- **Status Field**: Shows current print status
- **Filters**: Filter by TDPrint status (Pending/Printed/Failed)

### Products
- **TDPrint Tab**: Configure label templates per product
- **Auto Print**: Enable automatic printing for specific products
- **Template Names**: Must match templates available in TDPrint

### Configuration
- **Multiple Configs**: Support for different printer setups
- **Connection Testing**: Verify API connectivity
- **Status Monitoring**: Track last connection test

## API Endpoints

The module provides REST API endpoints for TDPrint communication:

### GET `/tdprint/api/pickings`
Returns pending delivery orders for printing.

### GET `/tdprint/api/products`  
Returns product data with TDPrint settings.

### POST `/tdprint/api/pickings/{id}/done`
Marks delivery order as printed.

### POST `/tdprint/api/pickings/{id}/failed`
Marks delivery order print as failed.

**Authentication**: All endpoints require `X-API-Key` header.

## Architecture

```
┌─────────────────┐    REST API    ┌─────────────────┐
│   Odoo Server   │ ◄─────────────► │ TDPrint (macOS) │
│                 │                 │                 │
│ • Business Data │                 │ • Label Design  │
│ • Print Requests│                 │ • Print Preview │
│ • Status Track  │                 │ • Brother Driver│
└─────────────────┘                 └─────────────────┘
```

## Development

### Structure
```
tdprint_connector/
├── models/
│   ├── stock_picking.py      # Delivery order extensions
│   ├── product_template.py   # Product TDPrint settings  
│   └── tdprint_config.py     # API configuration
├── controllers/
│   └── main.py              # REST API endpoints
├── views/
│   ├── stock_picking_views.xml
│   ├── product_template_views.xml
│   └── tdprint_config_views.xml
├── security/
│   └── ir.model.access.csv   # Access permissions
└── static/description/
    ├── index.html           # Odoo Apps description
    ├── icon.png            # Module icon
    └── screenshots/        # Feature screenshots
```

### Contributing
1. Fork this repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

## Troubleshooting

### Connection Issues
- ✅ Verify TDPrint API is enabled
- ✅ Check firewall settings on Mac
- ✅ Confirm IP address in Odoo configuration
- ✅ Test API key matches TDPrint settings

### Print Status Stuck
- ✅ Check TDPrint app is running
- ✅ Verify printer connection
- ✅ Review TDPrint logs in app
- ✅ Restart TDPrint API if needed

### Button Not Visible
- ✅ Confirm delivery order is confirmed/done
- ✅ Check user permissions (stock user/manager)
- ✅ Verify module installation
- ✅ Clear browser cache

## Support

- 📖 **Documentation**: Available in TDPrint for macOS
- 🌐 **Website**: [tdprint.app](https://tdprint.app)
- 🐛 **Issues**: Report bugs via GitHub Issues
- 💬 **Community**: Odoo Apps Store reviews

## License

This project is licensed under the GNU Lesser General Public License v3.0 (LGPL-3.0).  
See [LICENSE](LICENSE) file for details.

## Credits

**Developed by**: TDPrint Team  
**Compatible with**: Odoo 18.0, TDPrint for macOS, Brother TD-4550DNWB  
**Category**: Inventory Management  

---

*Ready to print professional labels with your Brother printer? Install TDPrint Connector and transform your Odoo delivery workflow.*