from simaptic.server.core.db.base import SessionLocal
from simaptic.server.core.exceptions import ModuleValidationException
from simaptic.server.core.module_context import ModuleContext
from simaptic.server.core.module_models import ModuleResult
from simaptic.server.utils.option_util import coerce_legacy_value


class Module:
    @staticmethod
    def generate(context: ModuleContext) -> ModuleResult:
        main_menu = context.main_menu
        params = dict(context.params)
        script_end = "\nInvoke-RunAs "

        # if a credential ID is specified, try to parse
        cred_id = params["CredID"]
        if cred_id != "":
            with SessionLocal() as db:
                cred = main_menu.credentialsv2.get_by_id(db, cred_id)

                if not cred:
                    raise ModuleValidationException("CredID is invalid!")

                if cred.credtype != "plaintext":
                    raise ModuleValidationException(
                        "[!] A CredID with a plaintext password must be used!"
                    )

                if cred.domain != "":
                    params["Domain"] = cred.domain
                if cred.username != "":
                    params["UserName"] = cred.username
                if cred.password != "":
                    params["Password"] = "'" + cred.password + "'"

        if (
            params["Domain"] == ""
            or params["UserName"] == ""
            or params["Password"] == ""
        ):
            raise ModuleValidationException(
                "[!] Domain/UserName/Password or CredID required!"
            )

        for option, raw_value in params.items():
            values = coerce_legacy_value(raw_value)
            if (
                option.lower() != "agent"
                and option.lower() != "credid"
                and values
                and values != ""
            ):
                if isinstance(raw_value, bool):
                    # Native boolean -> [switch]: bare flag only when set,
                    # never "-Option 'False'".
                    if raw_value:
                        script_end += " -" + str(option)
                else:
                    script_end += " -" + str(option) + " '" + str(values) + "'"

        return context.finish(script_end)
