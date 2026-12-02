"""Ganchos vazios para prospecção e envios dos próximos módulos."""

from dataclasses import dataclass, field


@dataclass
class ProspectingStatus:
    """Estado local da prospecção. A lista de envios fica vazia neste módulo."""

    running: bool
    sends: list[str] = field(default_factory=list)
    message: str = ""


class ProspectingStub:
    """Marca iniciar ou pausar sem coletar vagas e sem enviar currículo."""

    def __init__(self) -> None:
        self._running = False

    def start(self) -> str:
        """Marca a prospecção como ligada, sem chamada externa."""
        self._running = True
        return (
            "Prospecção marcada como ligada. A coleta e o envio entram nos próximos módulos. "
            "Nenhum currículo foi enviado."
        )

    def pause(self) -> str:
        """Marca a prospecção como pausada."""
        self._running = False
        return "Prospecção pausada. Nenhum envio foi feito."

    def status(self) -> ProspectingStatus:
        """Devolve o estado local e uma lista vazia de envios."""
        if self._running:
            message = "A prospecção está marcada como ligada, mas este módulo ainda não envia nada."
        else:
            message = "A prospecção está pausada. Ainda não há envios registrados."
        return ProspectingStatus(running=self._running, sends=[], message=message)
