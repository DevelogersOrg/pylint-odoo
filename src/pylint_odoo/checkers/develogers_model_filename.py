import os

from astroid import nodes
from pylint.checkers import BaseChecker, utils

from .odoo_addons import OdooAddons

ODOO_MSGS = {
    "C9101": (
        "Odoo model file layout: %s",
        "odoo-model-filename",
        "Use one Odoo model per file and name the file after the model, replacing dots with underscores.",
        {"default_enabled": False},
    ),
}


class DevelogersModelFilenameChecker(BaseChecker):
    name = "odoolint"
    msgs = ODOO_MSGS
    get_odoo_models_class = OdooAddons.get_odoo_models_class

    @utils.only_required_for_messages("odoo-model-filename")
    def leave_module(self, node):
        if not node.file:
            return
        directory, filename = os.path.split(node.file)
        if os.path.basename(directory) != "models" or filename == "__init__.py":
            return

        models = {}
        unresolved = False
        for child in node.body:
            if not isinstance(child, nodes.ClassDef) or not self.get_odoo_models_class(child):
                continue
            model_name = self._get_literal_model_name(child)
            if model_name is None:
                unresolved = True
                continue
            models.setdefault(model_name, child)

        if len(models) > 1:
            model_names = ", ".join(sorted(models))
            self.add_message(
                "odoo-model-filename", node=node, args=(f"Use one Odoo model per file (found {model_names})",)
            )
        elif models and not unresolved:
            model_name, class_node = next(iter(models.items()))
            expected = model_name.replace(".", "_") + ".py"
            if filename != expected:
                self.add_message(
                    "odoo-model-filename", node=class_node, args=(f"Model {model_name!r} should be in {expected!r}",)
                )

    @staticmethod
    def _get_literal_model_name(class_node):
        attribute = "_name" if "_name" in class_node.locals else "_inherit"
        assignments = class_node.locals.get(attribute, ())
        if len(assignments) != 1:
            return None
        assignment = assignments[0].parent
        if not isinstance(assignment, (nodes.Assign, nodes.AnnAssign)) or assignment.parent is not class_node:
            return None
        value = assignment.value
        if isinstance(value, nodes.Const) and isinstance(value.value, str) and value.value:
            return value.value
        return None
