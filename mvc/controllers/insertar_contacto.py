import os
import web
from mvc.models.model_contactos import ModelContactos

render = web.template.render('mvc/views', base='template')

class InsertarContacto:

    # Renderizar el archivo insertar_contacto.html(ver la página)
    def GET(self):
        return render.insertar_contacto() #type: ignore

    # Recibe los input del formulario y accede a cada uno
    # utilizando el atributo 'name'
    def POST(self):
        # Accede a los datos del formulario 'contactos'. la variable "foto={}" se agrega para que el formulario pueda recibir archivos
        formulario = web.input(foto={})
        #Obtiene el valor del input nombre
        nombre = formulario['nombre']
        #Obtiene el valor del input email
        email = formulario['email']
        #Obtiene el valor del input telefono
        telefono = formulario['telefono']

        archivo = formulario['foto']  # Obtiene el archivo de la foto de perfil
        # basename evita que el nombre del archivo incluya rutas (ej. ../../algo)
        foto = os.path.basename(archivo.filename.replace("\\", "/"))  # Obtiene el nombre del archivo

        # Las fotos se guardan en static/fotos (carpeta que web.py sirve como /static/fotos)
        ruta = os.path.join('static/fotos', foto)  # Ruta donde se guardará la foto
        with open(ruta, 'wb') as file: # Abre el archivo en modo binario para escritura
            file.write(formulario.foto.file.read())  # Guarda el archivo en la ruta especificada

        # Imprime los datos para verificar que se obtienen los valores
        # de forma correcta
        #print(f"Nombre: {nombre}")
        #print(f"Email: {email}")
        #print(f"Teléfono: {telefono}")

        #contenido_bytes = archivo.file.read()  # Lee el contenido del archivo como bytes

        model_contactos = ModelContactos()

        datos = model_contactos.insertarContacto(nombre,email,telefono,foto)

        # Línea agregada por mí para renderizar la página
        web.header('Content-Type', 'text/html')
        html = """
            <h1>Contacto almacenado correctamente</h1>
            <a href='/contactos'>Regresar</a>
        """
        return html