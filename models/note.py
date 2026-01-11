from odoo import models, fields

class TpNote(models.Model):
    _name = "tp.note"
    _description = "Note Interne"

    student_name = fields.Char(string="Nom de l'étudiant", required=True)
    matiere = fields.Char(string="Matière")
    note = fields.Float(string="Note")
    date_examen = fields.Date(string="Date de l'examen")
    statut = fields.Selection([
        ('valide', 'Validé'),
        ('rattrapage', 'Rattrapage'),
    ], string="Résultat", default='valide')