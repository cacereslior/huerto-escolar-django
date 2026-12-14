# Huerto escolar

Aplicación local en Django para registrar cuentas y gestionar cultivos. Cada cuenta puede crear cultivos y consultar su propio listado y los detalles correspondientes.

La interfaz se adapta a móvil y escritorio. La portada usa una imagen generada para el proyecto y las pantallas de cuenta y cultivos comparten la misma navegación y estilo visual. Las tipografías se sirven desde el proyecto y sus licencias están en `static/fonts/`.

## Puesta en marcha

Desde PowerShell, abre la carpeta que contiene `manage.py`. Usa Python 3.14 con Django 5.2.8 o una revisión posterior de la serie 5.2.

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py runserver
```

Abre `http://127.0.0.1:8000/`. En la portada, pulsa **Crear cuenta** para comenzar. SQLite genera `db.sqlite3` al aplicar las migraciones. La configuración de Django está preparada para el laboratorio local.

## Comprobaciones automatizadas

Desde la raíz del proyecto, ejecuta lo siguiente en otra terminal o después de detener el servidor con `Ctrl+C`.

```powershell
.\.venv\Scripts\python.exe manage.py check
.\.venv\Scripts\python.exe manage.py makemigrations --check --dry-run
.\.venv\Scripts\python.exe manage.py test
```

Las pruebas crean su propia base de datos de prueba. Cubren registro con sesión, login, errores de contraseña, cierre de sesión con CSRF, acceso anónimo, retorno con `next`, rechazo de destinos externos, validación del formulario y aislamiento entre dos cuentas.

## Recorrido de 15 etapas

La secuencia organiza el proyecto según la consigna disponible. Coteja la numeración y los títulos con la guía original en Aula+.

1. Verificar Python 3.14 y crear el entorno virtual.
2. Instalar la versión de Django indicada en `requirements.txt`.
3. Revisar el punto de entrada `manage.py` y la configuración de `huerto`.
4. Localizar la app `cultivos` en `INSTALLED_APPS`.
5. Seguir las rutas desde `huerto/urls.py` hasta `cultivos/urls.py`.
6. Revisar la plantilla base y la navegación según el estado de la sesión.
7. Leer el modelo `Cultivo` y su relación con la cuenta propietaria.
8. Aplicar la migración inicial y preparar SQLite.
9. Registrar una cuenta con `UserCreationForm` y comprobar la sesión automática.
10. Usar `LoginView` y observar el error de una contraseña incorrecta.
11. Cerrar la sesión mediante el formulario POST.
12. Abrir una vista privada sin sesión y volver a ella mediante `next`.
13. Crear un cultivo con `CultivoForm` y revisar cómo la vista asigna el propietario.
14. Verificar el listado y el detalle con dos cuentas.
15. Ejecutar las pruebas y revisar `.gitignore` antes de preparar el repositorio.

## Demostración de laboratorio y reto final

Marca estas diez comprobaciones durante la demostración. Crea dos cuentas de práctica, A y B, y guarda la URL de detalle del cultivo de A para probar el acceso con B.

- [ ] Registra la cuenta A. Debe abrirse **Mis cultivos** y aparecer el nombre de la cuenta en la navegación.
- [ ] Cierra sesión desde el botón. Debe mostrarse de nuevo el formulario de inicio de sesión.
- [ ] Intenta entrar como A con una contraseña incorrecta. Debe mostrarse el error en el formulario.
- [ ] Inicia sesión como A con la contraseña correcta desde `/cuentas/login/`. Debe abrirse **Mis cultivos**.
- [ ] Cierra sesión y abre `/cultivos/`. Comprueba que la URL de login incluye `next` y que al autenticarte vuelves a **Mis cultivos**.
- [ ] Crea un cultivo como A. Después de guardarlo, comprueba el nombre y la fecha en el detalle y copia su URL.
- [ ] Registra la cuenta B y crea otro cultivo. Verifica que cada cuenta ve solo su propio cultivo en **Mis cultivos**.
- [ ] Con B, abre la URL guardada del cultivo de A y comprueba el HTTP 404. Con A, comprueba que esa misma URL abre el detalle.
- [ ] Ejecuta `manage.py test` con el Python del entorno y verifica que finaliza con `OK`.
- [ ] Confirma que `.gitignore` excluye `.venv/`, `db.sqlite3` y `.env`. Cuando exista el repositorio local, puedes comprobar las reglas con `git check-ignore .venv/ db.sqlite3 .env`.

La consigna indica entregar en Aula+ el enlace del repositorio de GitHub y demostrar el proyecto en el laboratorio. En la información disponible las capturas no figuran como requisito.

## Qué se hizo y cómo se verificó

1. El panel de Mesa de tareas envió la consigna a la PC y recibió el proyecto generado.
2. Se cotejó el artefacto de Claude y se completaron la portada, los archivos estáticos, las rutas de cuenta, el panel administrativo y los campos de especie y notas.
3. Se ejecutaron `manage.py check`, `manage.py makemigrations --check --dry-run` y `manage.py test`. Las 12 pruebas pasaron y no hubo migraciones pendientes.
4. En el navegador, una cuenta de demostración se registró e inició sesión, creó un cultivo y vio su detalle. El formulario mostró un error ante una contraseña incorrecta.
5. Una segunda cuenta no vio el cultivo en su listado y recibió HTTP 404 al acceder al mismo detalle.
6. Se capturó el detalle del cultivo con datos ficticios. El paquete incluye esta evidencia.

Para revisar el administrador, ejecuta `python manage.py createsuperuser` y abre `http://127.0.0.1:8000/admin/` en el entorno local. Las cuentas normales usan las pantallas de registro, acceso y cultivos.

En el laboratorio, una **URL** enlaza una dirección con una **vista**. La vista controla la sesión y el propietario, usa el **modelo** para consultar o guardar los datos y entrega ese resultado a la **plantilla** que muestra la página.
