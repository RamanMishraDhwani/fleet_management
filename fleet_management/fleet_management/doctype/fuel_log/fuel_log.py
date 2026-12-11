# Copyright (c) 2026, Raman Mishra and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class FuelLog(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		fuel_cost: DF.Currency
		fuel_date: DF.Date
		fuel_quantity_litres: DF.Float
		fuel_station: DF.Data | None
		odometer_km: DF.Int
		trip: DF.Link | None
		vehicle: DF.Link
	# end: auto-generated types

	_DOCTYPE_NAME = "Fuel Log"
