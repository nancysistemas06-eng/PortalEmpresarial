from oauth2_provider.oauth2_validators import OAuth2Validator


class PortalOAuth2Validator(OAuth2Validator):

    oidc_claim_scope = {
        **OAuth2Validator.oidc_claim_scope,
        "rol": "profile",
        "acceso_inventario": "profile",
        "acceso_incidencias": "profile",
    }

    def get_additional_claims(self):
        return {
            "name": lambda r: r.user.get_full_name() or r.user.username,
            "given_name": lambda r: r.user.first_name,
            "family_name": lambda r: r.user.last_name,
            "preferred_username": lambda r: r.user.username,
            "email": lambda r: r.user.email,
            "rol": lambda r: r.user.rol,
            "acceso_inventario": lambda r: r.user.acceso_inventario,
            "acceso_incidencias": lambda r: r.user.acceso_incidencias,
        }