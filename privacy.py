"""Outils de confidentialité locale.

Le projet évite volontairement les noms, courriels, adresses et données très identifiantes.
"""

from __future__ import annotations

import hashlib


def anonymize_identifier(raw_id: str) -> str:
    """Transforme un identifiant local en empreinte courte non réversible."""
    digest = hashlib.sha256(raw_id.encode("utf-8")).hexdigest()
    return f"anon_{digest[:10]}"


def privacy_notice() -> str:
    return (
        "Vos données de cycle sont sensibles. Gardez-les localement, "
        "ne les partagez qu’avec consentement explicite, et évitez d’y inclure "
        "nom complet, adresse, téléphone ou courriel."
    )
