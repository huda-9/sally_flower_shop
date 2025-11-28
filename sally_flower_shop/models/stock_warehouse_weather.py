from odoo import models, fields
import requests
from odoo.exceptions import ValidationError

class FlowerShopWeather(models.Model):
    _name = 'flower.shop.weather'
    _description = 'Weather Records for Warehouses'

    warehouse_id = fields.Many2one('stock.warehouse')
    temperature = fields.Float()
    pressure = fields.Float()
    humidity = fields.Float()
    wind_speed = fields.Float()
    rain_volume = fields.Float()
    description = fields.Char()
    capture_time = fields.Datetime()

class StockWarehouse(models.Model):
    _inherit = 'stock.warehouse'

    weather_ids = fields.One2many('flower.shop.weather', 'warehouse_id')

    def _get_api_key(self, raise_error=True):
        api_key = self.env["ir.config_parameter"].sudo().get_param("flower_shop.weather_api_key")
        if not api_key and raise_error:
            raise ValidationError("API key not set.")
        return api_key

    def get_weather(self, show_error=True):
        self.ensure_one()
        api_key = self._get_api_key(show_error)
        url = f"https://api.openweathermap.org/data/2.5/weather?lat=25.2582&lon=55.3047&appid={api_key}"
        try:
            res = requests.get(url, timeout=10)
            res.raise_for_status()
            data = res.json()
            self.env["flower.shop.weather"].create({
                "warehouse_id": self.id,
                "description": data["weather"][0]["description"],
                "pressure": data["main"]["pressure"],
                "temperature": data["main"]["temp"],
                "humidity": data["main"]["humidity"] / 100,
                "wind_speed": data["wind"]["speed"],
                "rain_volume": data.get("rain", {}).get("1h", 0),
                "capture_time": fields.Datetime.now(),
            })
        except Exception as e:
            if show_error:
                raise ValidationError(str(e))

    def get_forecast_all_warehouses(self, show_error=True):
        flower_serials_to_water = self.env["stock.lot"]
        for wh in self.search([]):
            try:
                api_key = wh._get_api_key(show_error)
                url = f"https://api.openweathermap.org/data/2.5/weather?lat=25.2582&lon=55.3047&appid={api_key}"
                res = requests.get(url, timeout=10)
                res.raise_for_status()
                entries = res.json()
                # If rain today, mark all flowers watered
                if entries.get("rain", {}).get("1h", 0) > 0.2:
                    flower_products = self.env["product.product"].search([("is_flower", "=", True)])
                    quants = self.env["stock.quant"].search([
                        ("product_id", "in", flower_products.ids),
                        ("location_id", "=", wh.lot_stock_id.id)
                    ])
                    flower_serials_to_water |= quants.lot_id
            except:
                pass
        for serial in flower_serials_to_water:
            self.env["flower.shop.water"].create({"lot_id": serial.id})
