"""Estudio de nichos programado (launchd: herramientas/com.alucinate.nichos.plist, cada día a las 9:15, justo después
de que se reinicie la cuota de la API a las 9:00 de España). Solo lee datos públicos y Analytics: no publica nada.
  Lunes y jueves: investigacion/radar.py (~1.300 unidades) + estudio diario sin búsquedas (~20, reutiliza el radar).
  Resto de días: investigacion/nichos_diario.py (~520 unidades).
  Domingo: además, investigacion/compilacion_semanal.py para el lote de guiones del lunes (~3 unidades).
Máximo de un día ~1.320 de 10.000: con 4 subidas (8.200) sigue cabiendo.
Lo lanza el python3.9 del sistema (tiene permiso de macOS para el Escritorio; /bin/zsh no) y este llama al venv.
Instalar (desde la raíz del proyecto):
  sed "s#__RAIZ__#$PWD#" herramientas/com.alucinate.nichos.plist > ~/Library/LaunchAgents/com.alucinate.nichos.plist
  launchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/com.alucinate.nichos.plist
"""
import datetime as dt, subprocess
from pathlib import Path

R = Path(__file__).resolve().parent.parent
PY = str(R / "subida" / ".venv" / "bin" / "python")


def aviso(texto):
    subprocess.run(["osascript", "-e", f'display notification "{texto}" with title "Alucínate con el mundo"'],
                   capture_output=True)


def correr(script, *args, log):
    log.write(f"-- {script} {' '.join(args)}\n"); log.flush()
    return subprocess.run([PY, str(R / "investigacion" / script), *args], cwd=R, stdout=log, stderr=log).returncode == 0


def main():
    hoy = dt.date.today()
    (R / "logs").mkdir(exist_ok=True)
    with open(R / "logs" / f"{hoy}-estudio-nichos.log", "a", encoding="utf-8") as log:
        log.write(f"== {dt.datetime.now():%F %T}\n")
        if hoy.isoweekday() in (1, 4):
            if not correr("radar.py", log=log):
                aviso("El radar ha fallado (ver logs)")
            ok = correr("nichos_diario.py", "--sin-busquedas", log=log)
            aviso("Radar y estudio de nichos listos: toca preparar el lote de guiones" if ok
                  else "El estudio de nichos ha fallado (ver logs)")
        elif not correr("nichos_diario.py", log=log):
            aviso("El estudio de nichos ha fallado (ver logs)")
        if hoy.isoweekday() == 7:
            aviso("Compilación semanal lista para los guiones del lunes" if correr("compilacion_semanal.py", log=log)
                  else "La compilación semanal ha fallado (ver logs)")


if __name__ == "__main__":
    main()
