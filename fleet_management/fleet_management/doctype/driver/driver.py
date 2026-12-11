# Copyright (c) 2026, Raman Mishra and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class Driver(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		driver_name: DF.Data
		license_expiry_date: DF.Data | None
		license_number: DF.Data
		phone: DF.Data | None
		status: DF.Literal["Active", "Inactive"]
	# end: auto-generated types

	_DOCTYPE_NAME = "Driver"
