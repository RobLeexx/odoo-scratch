from odoo import fields, models


class CrmLead(models.Model):
    _inherit = "crm.lead"

    x_design_service_type = fields.Selection(
        [
            ("brand_identity", "Brand identity design"),
            ("logo_design", "Logo design"),
            ("web_design", "Web design"),
            ("ux_ui_design", "UX/UI design"),
            ("social_media_design", "Social media design packs"),
            ("packaging_design", "Packaging design"),
            ("creative_retainer", "Monthly creative retainer"),
        ],
        string="Design Service Type",
    )
    x_estimated_project_duration = fields.Char(string="Estimated Project Duration")
    x_design_priority = fields.Selection(
        [
            ("low", "Low"),
            ("medium", "Medium"),
            ("high", "High"),
            ("urgent", "Urgent"),
        ],
        string="Design Priority",
    )
    x_brief_summary = fields.Text(string="Brief Summary")

