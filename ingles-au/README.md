# Inglés australiano para el trabajo

Guía de estudio con 225 frases de oficina en inglés australiano, con el original y el
significado en español. Se sirve en https://pabloagusto.vercel.app/ingles/.

- `fuente/datos.py`: las frases, por contexto.
- `fuente/generar.py`: genera la página. Desde esta carpeta:
  `python3 fuente/generar.py public --solo-web`
- `public/ingles/index.html`: la página compilada que publica Vercel.

Despliegue: proyecto de Vercel `ingles-au` (equipo prosperai), carpeta raíz `ingles-au`,
salida `public`. El sitio raíz `pabloagusto` reenvía `/ingles` a ese proyecto con una regla de
enrutamiento del proyecto, igual que hace con `/shefa`.

Fuente de las frases: carrusel «250 frases profesionales» de @dcfluency (Instagram).
Faltan Liderazgo 26–50, que no estaban en las capturas.
