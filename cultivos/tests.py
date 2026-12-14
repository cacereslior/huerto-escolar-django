from datetime import date
from urllib.parse import urlencode

from django.contrib.auth import SESSION_KEY, get_user_model
from django.test import Client, TestCase
from django.urls import reverse

from .models import Cultivo


class HuertoTests(TestCase):
    clave = 'Cosecha!nube-739'

    @classmethod
    def setUpTestData(cls):
        usuarios = get_user_model().objects
        cls.ana = usuarios.create_user(username='ana', password=cls.clave)
        cls.luis = usuarios.create_user(username='luis', password=cls.clave)
        cls.tomate = Cultivo.objects.create(
            propietario=cls.ana, nombre='Tomate', fecha_siembra=date(2026, 3, 10)
        )
        cls.acelga = Cultivo.objects.create(
            propietario=cls.luis, nombre='Acelga', fecha_siembra=date(2026, 3, 11)
        )

    def test_registro_inicia_sesion(self):
        url = reverse('registro')
        self.assertTemplateUsed(self.client.get(url), 'registration/registro.html')
        respuesta = self.client.post(url, {
            'username': 'maria', 'password1': self.clave, 'password2': self.clave,
        })
        self.assertRedirects(respuesta, reverse('cultivos:lista'))
        usuario = get_user_model().objects.get(username='maria')
        self.assertTrue(usuario.check_password(self.clave))
        self.assertEqual(self.client.session[SESSION_KEY], str(usuario.pk))

    def test_login_correcto_abre_el_listado(self):
        respuesta = self.client.post(reverse('login'), {
            'username': 'ana', 'password': self.clave,
        })
        self.assertRedirects(respuesta, reverse('cultivos:lista'))
        self.assertEqual(self.client.session[SESSION_KEY], str(self.ana.pk))

    def test_clave_incorrecta_muestra_error(self):
        respuesta = self.client.post(reverse('login'), {
            'username': 'ana', 'password': 'clave-incorrecta',
        })
        self.assertEqual(respuesta.status_code, 200)
        self.assertContains(respuesta, 'errorlist')
        self.assertEqual(
            respuesta.context['form'].non_field_errors().as_data()[0].code,
            'invalid_login',
        )
        self.assertNotIn(SESSION_KEY, self.client.session)

    def test_logout_acepta_post_con_csrf(self):
        cliente = Client(enforce_csrf_checks=True)
        cliente.force_login(self.ana)
        cliente.get(reverse('cultivos:lista'))
        url = reverse('logout')
        self.assertEqual(cliente.get(url).status_code, 405)
        self.assertEqual(cliente.post(url).status_code, 403)
        self.assertIn(SESSION_KEY, cliente.session)
        token = cliente.cookies['csrftoken'].value
        self.assertRedirects(cliente.post(url, {'csrfmiddlewaretoken': token}), reverse('login'))
        self.assertNotIn(SESSION_KEY, cliente.session)

    def test_rutas_privadas_redirigen_al_login_con_next(self):
        rutas = [
            reverse('cultivos:lista'),
            reverse('cultivos:crear'),
            reverse('cultivos:detalle', args=[self.tomate.pk]),
        ]
        for ruta in rutas:
            with self.subTest(ruta=ruta):
                respuesta = self.client.get(ruta)
                self.assertRedirects(respuesta, f'{reverse("login")}?next={ruta}')

    def test_login_conserva_next_y_vuelve_a_la_pagina_solicitada(self):
        destino = reverse('cultivos:crear')
        url = reverse('login')
        pagina = self.client.get(f'{url}?{urlencode({"next": destino})}')
        self.assertContains(pagina, f'name="next" value="{destino}"')
        respuesta = self.client.post(url, {
            'username': 'ana', 'password': self.clave, 'next': destino,
        })
        self.assertRedirects(respuesta, destino)

    def test_login_descarta_next_externo(self):
        respuesta = self.client.post(reverse('login'), {
            'username': 'ana', 'password': self.clave,
            'next': 'https://example.invalid/externo',
        })
        self.assertRedirects(respuesta, reverse('cultivos:lista'))

    def test_creacion_asigna_el_propietario_desde_la_sesion(self):
        self.client.force_login(self.ana)
        respuesta = self.client.post(reverse('cultivos:crear'), {
            'nombre': 'Rábano', 'especie': 'Raphanus sativus', 'notas': 'Primera hilera',
            'fecha_siembra': '2026-04-20', 'propietario': self.luis.pk,
        })
        cultivo = Cultivo.objects.get(nombre='Rábano')
        self.assertEqual(cultivo.propietario, self.ana)
        self.assertEqual(cultivo.especie, 'Raphanus sativus')
        self.assertEqual(cultivo.notas, 'Primera hilera')
        self.assertEqual(cultivo.fecha_siembra, date(2026, 4, 20))
        self.assertRedirects(respuesta, reverse('cultivos:detalle', args=[cultivo.pk]))

    def test_creacion_invalida_muestra_errores_y_no_guarda(self):
        self.client.force_login(self.ana)
        respuesta = self.client.post(reverse('cultivos:crear'), {
            'nombre': 'Rábano', 'fecha_siembra': '2026-02-30',
        })
        self.assertEqual(respuesta.status_code, 200)
        self.assertIn('fecha_siembra', respuesta.context['form'].errors)
        self.assertFalse(Cultivo.objects.filter(nombre='Rábano').exists())

    def test_listado_muestra_solo_los_cultivos_de_cada_cuenta(self):
        for usuario, propio, ajeno in (
            (self.ana, self.tomate, self.acelga),
            (self.luis, self.acelga, self.tomate),
        ):
            with self.subTest(usuario=usuario.username):
                self.client.force_login(usuario)
                respuesta = self.client.get(reverse('cultivos:lista'))
                self.assertQuerySetEqual(respuesta.context['cultivos'], [propio])
                self.assertContains(respuesta, propio.nombre)
                self.assertNotContains(respuesta, ajeno.nombre)

    def test_detalle_responde_200_al_propietario_y_404_a_otra_cuenta(self):
        url = reverse('cultivos:detalle', args=[self.tomate.pk])
        self.client.force_login(self.ana)
        self.assertContains(self.client.get(url), self.tomate.nombre)
        self.client.force_login(self.luis)
        self.assertEqual(self.client.get(url).status_code, 404)

    def test_panel_admin_solo_para_personal(self):
        url = reverse('admin:cultivos_cultivo_changelist')
        self.client.force_login(self.ana)
        self.assertRedirects(self.client.get(url), f'{reverse("admin:login")}?next={url}')
        administrador = get_user_model().objects.create_superuser('admin_prueba', password=self.clave)
        self.client.force_login(administrador)
        self.assertContains(self.client.get(url), 'Tomate')
