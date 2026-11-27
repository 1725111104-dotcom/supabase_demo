import os
import web
from mvc.models.model_contactos import ModelContactos

render = web.template.render('mvc/views', base='template')

class ActualizarContacto:

    def GET(self, id_contacto):

        model_contactos = ModelContactos()

        contacto = model_contactos.buscarContacto(id_contacto)

        print(contacto)

        return render.actualizar_contacto(contacto) #type: ignore

    def POST(self, id_contacto):
        form = web.input(foto={})

        nombre = form.nombre
        email = form.email
        telefono = form.telefono

        archivo = form['foto']

        if archivo.filename != "":
            foto = archivo.filename
            ruta = os.path.join('mvc/static/img', foto)
            with open(ruta, 'wb') as file:
                file.write(form.foto.file.read())
        else:
            foto = form.foto_actual

        model_contactos = ModelContactos()

        model_contactos.actualizarContacto(id_contacto, nombre, email, telefono, foto)

        raise web.seeother('/contactos')