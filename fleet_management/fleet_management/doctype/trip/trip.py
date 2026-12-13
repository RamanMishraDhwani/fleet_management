# Copyright (c) 2026, Raman Mishra and contributors
# For license information, please see license.txt

import frappe
from frappe import _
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

	def validate(self):
		active_statuses = ["Planned", "In Progress"]
		current_status = self.status or "Planned"

		# Completed and cancelled trips do not block a vehicle.
		if not self.vehicle or current_status not in active_statuses:
			return

		filters = {
			"vehicle": self.vehicle,
			"status": ["in", active_statuses],
		}

		# Exclude this Trip when it is being edited.
		if not self.is_new():
			filters["name"] = ["!=", self.name]

		active_trip = frappe.db.exists("Trip", filters)

		if active_trip:
			frappe.throw(
				_("This vehicle already has an active trip: {0}").format(active_trip)
			)