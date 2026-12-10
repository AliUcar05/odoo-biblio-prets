{
    'name': 'Médiathèque — prêts',
    'summary': "Exercice à rendre du chapitre 12 : les wizards",
    'version': '19.0.1.0.0',
    'category': 'Training',
    'author': 'HELB — Cours ERP',
    'license': 'LGPL-3',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/copy_views.xml',
        'wizard/loan_wizard_views.xml',
        'data/copy_data.xml',
    ],
    'application': True,
}
