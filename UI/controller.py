import flet as ft
from UI.view import View
from model.model import Model


class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def mostra_collegamenti(self, e):
        """
        Funzione che controlla prima se il valore dell'importo inserito sia valido (es. non deve essere una stringa) e
        poi popola "self._view.lista_visualizzazione" con le seguenti info
        * Numero di Filiali presenti
        * Numero di Collegamenti
        * Lista di Collegamenti che superano l'importo indicato come soglia
        """
        threshold = int(self._view.importo_medio_minimo.value)
        if threshold is not None or isinstance(threshold,str):
            self._model.costruisci_grafo(threshold)
            n_filiali = self._model.get_num_nodes()
            collegamenti = self._model.get_all_edges()
            n_collegamenti_fuori_range = self._model.get_num_edges()
            stringa_1= f"Numero di filiali: {n_filiali}"
            stringa_2 = f"Numero di Collegamenti: {n_collegamenti_fuori_range}"
            self._view.lista_visualizzazione.controls.append(ft.Text(stringa_1))
            self._view.lista_visualizzazione.controls.append(ft.Text(stringa_2))
            count = 1
            for c in collegamenti:
                n_1 = c[0]
                n_2 = c[1]
                importo_medio = c[2]
                stringa = f"{count}" + "} " + f"[{n_1[0]}({n_1[1]}) -> {n_2[0]}({n_2[1]})] -- Importo totale: €{float(importo_medio):.2f} "
                self._view.lista_visualizzazione.controls.append(ft.Text(stringa))
                count += 1
            self._view.update()
