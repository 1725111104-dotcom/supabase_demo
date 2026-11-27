import web
import logging
from mvc.models.model_contactos import ModelContactos

render = web.template.render('mvc/views', base='template')
logger = logging.getLogger(__name__)

class BorrarContacto:

    # Muestra los datos del contacto y pide confirmación antes de borrar
    def GET(self, id_contacto):

        model_contactos = ModelContactos()

        contacto = model_contactos.buscarContacto(id_contacto)

        print(contacto)

        return render.borrar_contacto(contacto) #type: ignore

    # Se ejecuta al confirmar: elimina el contacto
    # (borrar con POST evita que un simple enlace borre datos)
    def POST(self, id_contacto):

        model_contactos = ModelContactos()

        resultado = model_contactos.borrarContacto(id_contacto)

        # Si el hash es inválido o el contacto no existe, resultado viene vacío
        if not resultado:
            logger.warning("Borrar: contacto no encontrado o ID inválido: %s", id_contacto)
            web.header('Content-Type', 'text/html; charset=utf-8')
            return """
                <h1>No se pudo borrar: contacto no encontrado</h1>
                <a href='/contactos'>Regresar</a>
            """

        logger.info("Contacto borrado: %s", id_contacto)
        raise web.seeother('/contactos')