# Panel de rotación laboral – IBM HR Analytics

## Descripción

Este proyecto presenta de manera interactiva los resultados del análisis exploratorio de datos realizado con el conjunto IBM HR Analytics Employee Attrition & Performance, compuesto por información de 1.470 empleados.

El tablero permite explorar características laborales y demográficas mediante filtros por departamento y edad. Incluye indicadores descriptivos, visualizaciones sobre la distribución de los empleados y la rotación laboral, una tabla de consulta y la interpretación de la prueba estadística desarrollada en la Tarea 3.

Los resultados facilitan la identificación de patrones relacionados con las características laborales de los empleados. Su interpretación es descriptiva y no establece relaciones de causalidad.

## Hallazgos principales

- El conjunto de datos analizado contiene 1.470 registros de empleados.
- La proporción general de rotación registrada es del 16,12 %.
- El ingreso mensual promedio es de $6.502,93, con una desviación estándar aproximada de $4.708.
- Se observa una asociación positiva entre el nivel del cargo y el ingreso mensual (r = 0,95).
- La prueba t de Welch obtuvo un valor p de 0,15925. Con un nivel de significancia de 0,05, no se encontró evidencia estadística suficiente para afirmar que los ingresos promedio sean diferentes entre los grupos de empleados que viajan frecuentemente y los que viajan raramente.

## Archivos del proyecto

- `app.py`: código fuente de la aplicación desarrollada en Streamlit.
- `WA_Fn-UseC_-HR-Employee-Attrition (1).csv`: conjunto de datos utilizado.
- `requirements.txt`: dependencias necesarias para ejecutar la aplicación.
- `README.md`: documentación del proyecto.

## Ejecución local

1. Instalar Python.
2. Instalar las dependencias con el comando:

   `pip install -r requirements.txt`

3. Ejecutar la aplicación con:

   `streamlit run app.py`

## Publicación

El panel se encuentra publicado en Streamlit Community Cloud.

[Ver panel interactivo]([https://yessi-coscuez--tarea4-dashboard-rotacion-empleados-app-pz1hfp.streamlit.app/](https://yessi-coscuez--tarea4-dashboard-rotacion-empleados-app-pz1hfp.streamlit.app/)

## Información académica

**Estudiante:** Yesica Fabiola Riveros Moreno  
**Curso:** Programación para el análisis de datos – 203008069  
**Universidad:** Universidad Nacional Abierta y a Distancia – UNAD  
**Grupo:** 23  
**Año:** 2026

## Evidencia visual

![Captura del dashboard](<img width="1906" height="982" alt="image" src="https://github.com/user-attachments/assets/3574f714-ad8f-444d-b6bb-f8477ed92e39" />
)


