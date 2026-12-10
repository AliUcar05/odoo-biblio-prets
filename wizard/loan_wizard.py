from odoo import fields, models
from odoo.exceptions import UserError


class BiblioLoanWizard(models.TransientModel):
    _name = 'biblio.loan.wizard'
    _description = "Prêt de plusieurs exemplaires"

    def _default_copies(self):
        return self.env['biblio.copy'].browse(
            self.env.context.get('active_ids', [])
        )

    partner_id = fields.Many2one('res.partner', string='Lecteur', required=True)
    start_date = fields.Date('Début', required=True, default=fields.Date.context_today)
    end_date = fields.Date('Retour prévu', required=True)
    copy_ids = fields.Many2many(
        'biblio.copy', string='Exemplaires', required=True, default=_default_copies
    )

    def action_loan(self):
        self.ensure_one()

        if self.end_date < self.start_date:
            raise UserError("La date de retour ne peut pas être avant la date de début.")

        # Vérifier tous les exemplaires avant de créer les prêts.
        for copy in self.copy_ids:
            if copy.state != 'available':
                raise UserError("L'exemplaire %s n'est pas disponible." % copy.name)

        # Créer un prêt pour chaque exemplaire et modifier son état.
        for copy in self.copy_ids:
            self.env['biblio.loan'].create({
                'copy_id': copy.id,
                'partner_id': self.partner_id.id,
                'start_date': self.start_date,
                'end_date': self.end_date,
            })
            copy.state = 'loaned'

        return {'type': 'ir.actions.act_window_close'}
