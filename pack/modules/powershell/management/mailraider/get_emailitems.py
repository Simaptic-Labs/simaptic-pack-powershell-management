from simaptic.server.core.module_context import ModuleContext
from simaptic.server.core.module_models import ModuleResult


class Module:
    @staticmethod
    def generate(context: ModuleContext) -> ModuleResult:
        module = context.module
        params = context.params
        folder_name = params["FolderName"]
        max_emails = params["MaxEmails"]

        script_end = f"\nGet-OutlookFolder -Name '{folder_name}' | Get-EmailItems -MaxEmails {max_emails}"

        outputf = params.get("OutputFunction", "Out-String")
        script_end += (
            f" | {outputf} | "
            + '%{$_ + "`n"};"`n'
            + str(module.name.split("/")[-1])
            + ' completed!"'
        )

        return context.finish(script_end)
