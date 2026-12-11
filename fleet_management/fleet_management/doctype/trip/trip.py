# Copyright (c) 2026, Raman Mishra and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class Trip(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		distance: DF.Float
		driver: DF.Link
		from_location: DF.Data
		status: DF.Literal["Planned", "In Progress", "Completed", "Cancelled"]
		to_location: DF.Data
		trip_date: DF.Date
		trip_reference: DF.Data | None
		vehicle: DF.Link
	# end: auto-generated types

	_DOCTYPE_NAME = "Trip"
