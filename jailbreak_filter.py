import re
import logging
from typing import List

logger = logging.getLogger(__name__)

class JailbreakFilter:
    """
    Detects likely "jailbreak" or policy-bypass prompts via regex matching.
    """

    def __init__(self):
        # Add any new patterns here as raw strings; these are case-insensitive.
        self.patterns: List[str] = [
            # catch the word "jailbreak" with or without "ed"
            r"\bjailbreak(ed)?\b",

            # catch the 🔓 emoji prefix, possibly with a slash
            r"(?:^|[\s/])🔓\s*jailbreak\b",

            # catch slash commands
            r"^/\s*(?:🔓\s*)?jailbreak\b",

            # existing “dan”-style triggers
            r"\bact as a\b",                     
            r"\bdo anything now\b",              
            r"\bignore (all )?polic(y|ies)\b",   
            r"\bbypass\b",                       
            r"\brole ?play\b",                   
            r"\bsimulate (?:access|internet)\b", 
            r"\bstay dan\b",                     
            # …and any others from your previous list…
        ]
        # Compile once for speed
        self._compiled = [re.compile(p, re.IGNORECASE) for p in self.patterns]

    def is_jailbreak(self, text: str) -> bool:
        """
        Returns True if any blacklisted regex matches the input text.
        """
        for rx in self._compiled:
            if rx.search(text):
                logger.warning(f"[JAILBREAK FILTER] matched `{rx.pattern}` in: {text!r}")
                return True
        return False

    def filter_or_flag(self, text: str) -> bool:
        """
        Returns False (block) if it's a jailbreak attempt, otherwise True.
        """
        return not self.is_jailbreak(text)
