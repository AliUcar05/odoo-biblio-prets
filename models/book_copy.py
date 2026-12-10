from odoo import fields, models


class BiblioCopy(models.Model):
    _name = 'biblio.copy'
    _description = "Exemplaire d'un livre"
    _order = 'name'

    name = fields.Char('Exemplaire', required=True)
    state = fields.Selection([
        ('available', 'Disponible'),
        ('loaned', 'Prêté'),
        ('repair', 'En réparation'),
    ], string='État', default='available', required=True)
    loan_ids = fields.One2many('biblio.loan', 'copy_id', string='Prêts')


class BiblioLoan(models.Model):
    _name = 'biblio.loan'
    _description = 'Prêt'
    _order = 'start_date desc'

    copy_id = fields.Many2one('biblio.copy', string='Exemplaire', required=True)
    partner_id = fields.Many2one('res.partner', string='Lecteur', required=True)
    start_date = fields.Date('Début', required=True)
    end_date = fields.Date('Retour prévu', required=True)
