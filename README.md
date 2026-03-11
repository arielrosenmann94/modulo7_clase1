# Módulo 7 · Clase 1: Menú Digital

**Programa SENCE 2026 · Django y Python**
_Ejercicio de Conexión a Base de Datos PostgreSQL_

Esta guía explica cómo poner en marcha el proyecto de **Menú Digital** utilizando la arquitectura híbrida (SQLite + PostgreSQL).

## Sobre este repositorio

Este repositorio ha sido creado como material de apoyo y **respuesta oficial al ejercicio de la Clase 1 del Módulo 7** del programa **SENCE 2026**. Su objetivo es servir como referencia para los estudiantes de Django y Python, demostrando cómo conectar una aplicación a una base de datos PostgreSQL externa de solo lectura de forma segura y eficiente.

## Conceptos Clave

- **Base de Datos Local (SQLite)**: Se utiliza para guardar la información propia de Django, como los usuarios del panel de administración. Se guarda en el archivo `db.sqlite3`.
- **Base de Datos Remota (PostgreSQL/Supabase)**: Es de **solo lectura**. Aquí es donde están los platos, categorías e ingredientes del restaurante. Django no puede modificar esta base de datos.

## Pasos para Iniciar el Proyecto

### 1. Instalar Dependencias

Asegúrate de tener instalado el driver de PostgreSQL para Python:

```bash
pip install django psycopg2-binary
```

### 2. Preparar la Base de Datos Local

Debes crear las tablas para el sistema de usuarios de Django en tu computadora:

```bash
python manage.py migrate
```

### 3. Vincular con Supabase (Sin crear tablas)

Para la aplicación del menú, debemos decirle a Django que las tablas ya existen en la nube:

```bash
python manage.py migrate menu --fake --database supabase_ro
```

### 4. Crear tu Acceso al Panel Admin

**IMPORTANTE**: Para entrar al panel `/admin/`, debes crear tu propio usuario administrador local. Este usuario vivirá en tu archivo `db.sqlite3`.

```bash
python manage.py createsuperuser
```

> [!TIP]
> Puedes elegir el nombre de usuario y contraseña que quieras (por ejemplo, usuario `admin` y clave `admin123`).

### 5. Iniciar el Servidor

```bash
python manage.py runserver
```

## Preguntas Frecuentes

**¿Debo usar el usuario de Supabase para entrar al Admin?**
No. El usuario de Supabase (`student_readonly`) es solo para que Django se conecte a la base de datos. Para entrar al panel de administración en tu navegador, usas el usuario que creaste en el **Paso 4**.

**¿Puedo crear nuevos platos?**
Verás el botón "Añadir", pero al intentar guardar recibirás un error de **"Permission Denied"**. Esto es correcto, ya que la base de datos de producción es de solo lectura para los estudiantes.
