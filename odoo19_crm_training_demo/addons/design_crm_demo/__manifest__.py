{
    "name": "Design CRM Demo",
    "author": "OpenAI",
    "version": "19.0.1.0.0",
    "category": "Sales/CRM",
    "summary": "Demo CRM data for a design services company",
    "depends": ["crm", "contacts"],
    "data": [
        "security/ir.model.access.csv",
        "data/crm_demo_data.xml",
        "views/crm_lead_views.xml",
    ],
    "installable": True,
    "application": False,
    "license": "LGPL-3",
}
