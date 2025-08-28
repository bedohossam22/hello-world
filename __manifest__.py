{
    'name': 'Hello World',
    'version': '1.0',
    'author': 'Your Name',
    'category': 'Custom',
    'summary': 'A simple Hello World module',
    'description': 'Displays Hello World in Odoo.',
    'depends': ['base'],
    'data': [
        'views/hello_world_view.xml',
    ],
    'installable': True,
    'application': False,
}
