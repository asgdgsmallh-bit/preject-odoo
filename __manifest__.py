{
    'name': "App Two",
    'author': "Asgd Gsmallh",
    'category': "",
    'version': '17.0.0.1.0',
    'depends': ['base', 'sale_management', 'account', 'mail', 'contacts'
                ],
    'data': [
        'security/ir.model.access.csv',
        'security/security.xml',
        'data/sequence.xml',
        'data/data.xml',
        'views/base_menu.xml',
        'views/property_view.xml',
        'views/owner_view.xml',
        'views/tag.xml',
        'views/sale_order_view.xml',
        'views/res_partner.xml',
        'views/bulding_view.xml',
        'views/property_history_view.xml',
        'views/account_move_view.xml',
        'wizard/change_state_wizard_view.xml',
        'reports/property_report.xml',

    ],
    'assets': {
        'web.assets_backend': [
            'app_two/static/src/css/property.css',
            'app_two/static/src/components/listView/listView.css',
            'app_two/static/src/components/listView/listView.js',
            'app_two/static/src/components/listView/listView.xml',
            #'app_two/static/src/components/formView/formView.css',
            'app_two/static/src/components/formView/formView.js',
            'app_two/static/src/components/formView/formView.xml',



        ],
        'web.report_assets_common': ['app_two/static/src/css/font.css'],

    },
    'application': True,
}
