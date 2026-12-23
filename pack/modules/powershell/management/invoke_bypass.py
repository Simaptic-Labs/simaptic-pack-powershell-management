from simaptic.server.core.db.base import SessionLocal
from simaptic.server.core.module_context import ModuleContext
from simaptic.server.core.module_models import ModuleResult


class Module:
    @staticmethod
    def generate(context: ModuleContext) -> ModuleResult:
        main_menu = context.main_menu
        params = context.params
        obfuscate = context.obfuscate
        obfuscation_command = context.obfuscation_command
        script = ""

        with SessionLocal.begin() as db:
            for name in params["Bypasses"].split():
                bypass = main_menu.bypassesv2.get_by_name(db, name)
                if bypass:
                    script += bypass.code

        data = main_menu.modulesv2.finalize_module(
            script=script,
            script_end='"Bypass execution completed successfully."',
            obfuscate=obfuscate or params["Obfuscate"],
            obfuscation_command=(
                obfuscation_command
                if obfuscation_command != ""
                else params["ObfuscateCommand"]
            ),
        )
        return ModuleResult(data=data)
