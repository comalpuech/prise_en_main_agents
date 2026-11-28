"""Fabrique du modèle de chat partagé par les agents (agnostique du fournisseur)."""

from langchain.chat_models import init_chat_model
from langchain_core.language_models import BaseChatModel

from market_analyst.config import get_settings

# Nouvelles tentatives (avec backoff du SDK) sur erreurs transitoires, notamment
# les 429 de l'offre gratuite Gemini quand plusieurs agents appellent en parallèle.
LLM_MAX_RETRIES = 4


def get_llm(temperature: float = 0.0, **kwargs) -> BaseChatModel:
    """Retourne le ChatModel configuré via `langchain.chat_models.init_chat_model`.

    Fournisseur par défaut : Google AI Studio (Gemini, offre gratuite), clé dans
    GOOGLE_API_KEY. Changer LLM_MODEL suffit pour basculer de fournisseur.
    `kwargs` (timeout, max_retries…) est transmis tel quel à `init_chat_model`.
    """
    return init_chat_model(get_settings().llm_model, temperature=temperature, **kwargs)
