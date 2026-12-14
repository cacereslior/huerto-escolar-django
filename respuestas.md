# Respuestas de la guía de Django

## Lecciones 0 a 6

- **0.** `urls.py` decide qué vista atiende la dirección. El modelo consulta y guarda los datos.
- **1.** `pip install django`. El entorno virtual aísla las dependencias de cada proyecto.
- **2.** `python manage.py runserver`. Ctrl+C detiene el servidor. El proyecto reúne la configuración del sitio y cada app implementa una función.
- **3.** Sin registrar `cultivos`, Django no descubre sus modelos ni busca plantillas dentro de esa app. El nombre de una ruta permite referirse a ella en plantillas y redirecciones.
- **4.** Las variables se muestran con `{{ variable }}`. La directiva `extends` hereda la plantilla base. El contexto con la clave `titulo` se muestra con `{{ titulo }}`.
- **5.** `python manage.py migrate` aplica las migraciones. `filter()` devuelve un `QuerySet`. `__str__` define la representación textual del objeto.
- **6.** `python manage.py createsuperuser` crea un administrador. El modelo se registra en `admin.py`.

## Lecciones 7 a 13

- **7.** `<int:pk>` pasa un entero a la vista. Si no hay coincidencia, `get_object_or_404` devuelve HTTP 404. En un bucle de plantilla, `{% empty %}` se muestra cuando la colección está vacía.
- **8.** `{% csrf_token %}` protege el formulario frente a solicitudes falsificadas. Redirigir tras guardar evita un segundo POST al recargar. Abrir una URL en el navegador normalmente envía GET.
- **9.** `create_user` guarda la contraseña de forma segura. Una visita sin sesión tiene un `AnonymousUser`. Django almacena un hash de la contraseña. Comprobar si un usuario puede borrar cultivos es autorización.
- **10.** Incluir `django.contrib.auth.urls` habilita las rutas de autenticación. En Django 5, el cierre de sesión se hace con POST. El destino por defecto tras iniciar sesión se configura en `LOGIN_REDIRECT_URL`.
- **11.** Llamar a `login(request, usuario)` después de guardar abre la sesión de la cuenta recién creada. El formulario rechaza `12345678` porque es común y enteramente numérica.
- **12.** Una visita anónima a `/cultivos/` se redirige al login con `next`. `commit=False` permite asignar el propietario antes de guardar. Abrir un cultivo ajeno produce 404. Exigir sesión es autenticación y filtrar por propietario es autorización.
- **13.** Si Django no se encuentra, revisa qué entorno de Python está activo. Si el POST devuelve 403 por CSRF, verifica el token del formulario. Ante `NoReverseMatch`, comprueba el nombre y el espacio de nombres de la ruta, además del argumento `pk`.

## Simulacro final

1. Primero `makemigrations`, luego `migrate`.
2. La plantilla genera el HTML.
3. `LOGIN_REDIRECT_URL`.
4. `User.objects.create_user(...)`.
5. `@login_required`.
6. El cierre de sesión usa POST porque cambia el estado de la sesión.
7. `Cultivo.objects.filter(propietario=request.user)`, o la relación equivalente `request.user.cultivos.all()`.
8. `python manage.py makemigrations`.
