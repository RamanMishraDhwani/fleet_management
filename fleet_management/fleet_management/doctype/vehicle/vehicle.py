# Copyright (c) 2026, Raman Mishra and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class Vehicle(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		odometer_km: DF.Int
		registration_number: DF.Data
		status: DF.Literal["Available", "on Trip", "Under Maintenance", "Inactive"]
		vehicle_name: DF.Data
		vehicle_type: DF.Literal["Car", "Truck", "Van", "Bike"]
	# end: auto-generated types

	_DOCTYPE_NAME = "Vehicle"
