# TechNova Solutions - Sistema de Seguimiento de Hábitos
**Equipo:** [Carolina Monserrat Hermosillo Castañeda]
**Dominio:** Gestión de Hábitos y Productividad
**Fecha:** 10 de abril 2026

---

## ¿Qué problema resuelve?
Permite llevar un registro diario de sus habitos. Automatiza el seguimiento de las rachas de cumplimiento para mantener la motivacion del usuario de forma eficiente y segura, y eliminando la necesidad de registros manuales propensos a errores.

---

## Estructura de la Base de Datos
| Tabla             | Descripción                                             | Relación                                          |
|-------------------|---------------------------------------------------------|---------------------------------------------------|
| **usuarios**      | Almacena el perfil basico (nombre y correo electronico) | PK principal para las demas tablas                |
| **habitos**       | Contiene los hábitos creados, metas y la racha actual   | Relacionada con usuarios mediante usuario_id      |
| **cumplimientos** | Registra la fecha y hora exacta de cada cumplimiento    | Relacionada con habitos mediante habito_id        |

---

## Rutas de la API
| Método | Ruta                 | Funcionalidad                                                      | 
|--------|----------------------|--------------------------------------------------------------------|
| GET    | /                    | Carga la interfaz visual (HTML/JavaScript)                         |
| POST   | /api/habitos         | Registra un nuevo hábito en la base de datos                       |
| POST   | /api/cumplimientos   | Registra una actividad y dispara el calculo de racha (Tarea Pesada)|
| GET    | /api/resumen         | Consulta y devuelve la lista de habitos con sus rachas calculadas  |
| GET    | /health              | Verifica el estado de salud del contenedor y la conexion           |

---

## ¿Cuál es la tarea pesada y por qué bloquea el sistema?
Para cumplir con el requisito de la tarea pesada, le puse una pausa de 5 segundos al codigo usando time.sleep(5) justo cuando alguien registra un habito. Esto simula que el sistema esta haciendo un calculo muy dificil para sacar la racha.
Como mi aplicacion atiende las cosas de una en una, durante esos 5 segundos el servidor se queda "esperando" y se bloquea. Es decir, no puede responder ni atender a otras personas hasta que termine ese calculo.

---

## Cómo levantar el proyecto

# 1. Clonar el repositorio
git clone https://github.com/Bycar1/Proyecto-TechNova-Habitos.git

# 2. Crear las tablas en la base de datos
mysql -h TU_ENDPOINT_RDS -u admin -p < schema.sql

# 3. Construir la imagen de Docker
sudo docker build -t technova-habitos .

# 4. Encender el contenedor conectado a la base de datos
sudo docker run -d -p 5000:5000 \
  -e DB_HOST='TU_ENDPOINT_RDS' \
  -e DB_USER='admin' \
  -e DB_PASSWORD='TU_PASSWORD' \
  -e DB_NAME='technova_habitos' \
  technova-habitos

# 5. Abrir la aplicación en el navegador
http://TU_IP_DE_EC2:5000

## Checklist de Autoevaluación

El equipo debe revisar esto antes de entregar. Si algún punto no está marcado, la entrega está incompleta:

**ESTRUCTURA**
[x] El repositorio tiene exactamente la estructura pedida
[x] Todos los archivos tienen el nombre correcto
[x] Las evidencias tienen nombres descriptivos (no foto1.png)

**BASE DE DATOS**
[x] El archivo schema.sql existe y crea todas las tablas
[x] Hay mínimo 3 tablas con relaciones entre ellas
[x] La captura 01 muestra las tablas creadas en RDS

**APLICACIÓN**
[x] Hay mínimo 5 rutas HTTP funcionales
[x] Hay al menos una ruta GET que retorna datos de la BD
[x] La interfaz HTML abre correctamente en el navegador
[x] El time.sleep() de la tarea pesada está presente y es de 5+ segundos

**CONTENEDOR**
[x] El Dockerfile existe y hace docker build sin errores
[x] El contenedor corre con docker run usando variables de entorno
[x] Ninguna credencial está escrita directamente en app.py
[x] La aplicación es accesible desde el navegador con la IP de la EC2

**CALIDAD DE CÓDIGO**
[x] Todas las rutas tienen manejo de errores con try/except
[x] Todas las conexiones a BD se cierran en bloque finally
[x] Las consultas SQL usan %s, no concatenación de strings
[x] El código tiene comentarios explicando la lógica

**README**
[x] Describe el problema que resuelve
[x] Tiene la tabla de rutas completa
[x] Explica la tarea pesada con sus palabras
[x] Tiene los comandos para levantar el proyecto