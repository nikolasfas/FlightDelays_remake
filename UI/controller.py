import flet as ft


class Controller:
    def __init__(self, view, model):
        # the view, with the graphical elements of the UI
        self._view = view
        # the model, which implements the logic of the program and holds the data
        self._model = model


    def handleAnalizza(self, e):
        N = self._view._txtInCMin.value

        if not N:
            self._view._txt_result.controls.append(
                ft.Text("Inserisic un numero intero positivo", color="red")
            )
            self._view.update_page()
            return

        try:
            intN = int(N)
        except ValueError:
            self._view._txt_result.controls.append(
                ft.Text("Inserisic un numero intero positivo", color="red")
            )
            self._view.update_page()
            return

        self._model.getAllAirports()
        self._model.buildGraph(intN)
        nodes, edges = self._model.getGraphDetails()
        self._view._txt_result.controls.append(
            ft.Text(f"Grafo creato\nNumero di nodi: {len(nodes)}\nNumero di archi: {len(edges)}")
        )
        for node in nodes:
            self._view._ddAeroportoP.options.append(
                ft.dropdown.Option(
                    key=node.ID,
                    text=node.IATA_CODE,
                    data=node,
                )
            )
            self._view._ddAeroportoA.options.append(
                ft.dropdown.Option(
                    key=node.ID,
                    text=node.IATA_CODE,
                    data = node,
                )
            )
        self._view.update_page()

    def handleAeroporti(self, e):
        a1 = self._view._ddAeroportoP.value

        if not a1:
            self._view._txt_result.controls.append(
                ft.Text("Selezionare un aeroporto di partenza", color="red")
            )
            self._view.update_page()
            return

        aConn = self._model.handleAeroportiConnessi(a1)
        self._view._txt_result.controls.append(
            ft.Text(f"Aeroporti adiacenti: ")
        )
        for node in aConn:
            self._view._txt_result.controls.append(
                ft.Text(f"{str(node[0])} - {node[1]}")
            )
        self._view.update_page()

    def handleCerca(self, e):
        pass
