from types import SimpleNamespace

import ui.main_window as main_window


def test_ingreso_manual_abre_dialogo_y_actualiza_tabla(monkeypatch):
    producto = object()
    dialogos = []

    class DialogoFalso:
        def __init__(self, parent, codigo_escaneado, controller):
            self.producto_creado = producto
            dialogos.append((parent, codigo_escaneado, controller, self))

    controller = object()
    eventos = []
    entry_codigo = SimpleNamespace(
        focus=lambda: eventos.append("focus"))
    ventana = SimpleNamespace(
        controller=controller,
        entry_codigo=entry_codigo,
        wait_window=lambda dialogo: eventos.append(("wait", dialogo)),
        refrescar_tabla=lambda **kwargs: eventos.append(("refresh", kwargs)),
    )
    monkeypatch.setattr(main_window, "AgregarProductoDialog", DialogoFalso)

    main_window.MainWindow.on_ingreso_manual(ventana)

    assert dialogos[0][:3] == (ventana, "", controller)
    assert eventos == [
        ("wait", dialogos[0][3]),
        ("refresh", {"ir_al_ultimo": True}),
        "focus",
    ]
