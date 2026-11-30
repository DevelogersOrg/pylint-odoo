from astroid import nodes
from pylint.checkers import BaseChecker, utils

from .odoo_addons import OdooAddons

ODOO_MSGS = {
    "C9102": (
        "Explicit _table on an Odoo model should have a compatibility or SQL reason",
        "odoo-explicit-table",
        "Prefer the table name derived from _name. Justify an intentional override and migrate existing tables "
        "before removing it.",
        {"default_enabled": False},
    ),
}


class DevelogersExplicitTableChecker(BaseChecker):
    name = "odoolint"
    msgs = ODOO_MSGS
    get_odoo_models_class = OdooAddons.get_odoo_models_class

    @utils.only_required_for_messages("odoo-explicit-table")
    def visit_classdef(self, node):
        model_class = self.get_odoo_models_class(node)
        if not model_class or model_class[0] != "Model":
            return

        for declaration in node.locals.get("_table", ()):
            assignment = declaration.parent
            if (
                isinstance(declaration, nodes.AssignName)
                and isinstance(assignment, (nodes.Assign, nodes.AnnAssign))
                and assignment.parent is node
                and assignment.value is not None
            ):
                self.add_message("odoo-explicit-table", node=declaration)
