# Copyright (c) 2026, Raman Mishra and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class MaintenanceLog(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		cost: DF.Currency
		maintenance_date: DF.Date
		maintenance_type: DF.Literal["Service", "Repair", "Tyre Change", "Insurance"]
		notes: DF.SmallText | None
		odometer_km: DF.Int
		status: DF.Literal["Scheduled", "In Progress", "Completed"]
		vehicle: DF.Link
	# end: auto-generated types

	_DOCTYPE_NAME = "Maintenance Log"
