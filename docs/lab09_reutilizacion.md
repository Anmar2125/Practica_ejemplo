# Reutilización de Software — Laboratorio 09

## 1. Introducción

La reutilización de software consiste en aprovechar componentes existentes —como bibliotecas, frameworks, módulos o incluso sistemas completos— para construir nuevas aplicaciones con menor costo y tiempo de desarrollo. En lugar de programar desde cero, el ingeniero aprovecha soluciones probadas, reduciendo errores y mejorando la calidad del producto final.

Este enfoque es esencial en entornos donde la complejidad del sistema crece rápidamente, como en proyectos de automatización, robótica o control inteligente, donde integrar múltiples tecnologías requiere coherencia y modularidad.

## 3. Tipos de Reutilización de Software

La reutilización puede darse en diferentes niveles según la naturaleza del proyecto y las herramientas utilizadas:

### 3.1. Reutilización de Componentes
Consiste en el uso de módulos o bloques de código que realizan funciones específicas y que pueden integrarse fácilmente en otros sistemas. Ejemplo: módulos Python para el control del convertidor DC/DC o para procesar datos de sensores simulados.

### 3.2. Reutilización mediante Frameworks
Los frameworks proporcionan una estructura base sobre la cual se desarrolla una aplicación, promoviendo la modularidad y el mantenimiento.  
En este proyecto se utiliza **Streamlit** como framework para la creación del dashboard IoT, lo cual permite concentrarse en la lógica de visualización sin preocuparse por el manejo de interfaces gráficas desde cero.

### 3.3. Reutilización con Líneas de Producto de Software
Una línea de productos de software (LPS) es un conjunto de sistemas que comparten una arquitectura común pero que varían en ciertas características.  
En el caso de la microred, se pueden diseñar variantes del sistema: una versión educativa de simulación, otra conectada a hardware real (Raspberry Pi) y otra enfocada en optimización con Machine Learning.

### 3.4. Reutilización de Productos COTS (Commercial Off-The-Shelf)
Se refiere a la integración de productos comerciales o bibliotecas ya existentes que cumplen funciones específicas.  
Ejemplo: integrar bibliotecas como **scikit-learn**, **TensorFlow** o **pandas** para modelado y análisis de datos, en lugar de programar algoritmos de ML desde cero.

Cada nivel de reutilización aporta una ventaja distinta en términos de tiempo, calidad y escalabilidad del sistema, y su combinación permite construir una arquitectura robusta y evolutiva.

## 4. Aplicación al Proyecto “Microred Inteligente con ML y Gemelo Digital”

En este proyecto, la reutilización de software se aplica de manera integral para mejorar la eficiencia y escalabilidad del sistema. La microred combina simulación, control y análisis predictivo mediante componentes reutilizables y conectados.

### 4.1. Reutilización de Componentes
Los módulos del sistema —como la lectura de datos simulados, el cálculo de potencia y el control del convertidor DC/DC— se desarrollan como scripts Python independientes dentro de la carpeta `src/`.  
Esto permite reutilizarlos en diferentes fases del proyecto (por ejemplo, tanto en simulación como en pruebas reales con hardware).

### 4.2. Reutilización mediante Frameworks
El dashboard de monitoreo se desarrolla usando **Streamlit**, un framework que facilita la creación de interfaces web interactivas en Python.  
Gracias a este enfoque, se puede mantener una misma estructura de interfaz y solo cambiar la fuente de datos (Simulink, Raspberry Pi o archivo CSV) sin modificar la lógica de visualización.

### 4.3. Reutilización con Líneas de Producto de Software
El proyecto está diseñado para evolucionar hacia una familia de sistemas:
- **Versión de simulación:** basada únicamente en modelos de Simulink y datos generados.
- **Versión híbrida:** con Raspberry Pi actuando como controlador y fuente de datos.
- **Versión predictiva:** que incluye modelos de Machine Learning para detectar fallas y optimizar la eficiencia energética.

Todas estas versiones comparten los mismos módulos base, cumpliendo el principio de las líneas de producto de software.

### 4.4. Reutilización de Productos COTS
Se emplean bibliotecas de código abierto ampliamente validadas como:
- **pandas** para manejo de datos.
- **scikit-learn** para modelado ML.
- **matplotlib / plotly** para visualización.
Estas herramientas COTS reducen el tiempo de desarrollo y garantizan estabilidad al incorporar soluciones ya probadas en la comunidad científica y profesional.

En conjunto, estos niveles de reutilización hacen que el sistema sea **modular, adaptable y preparado para futuras ampliaciones**, como la incorporación de baterías, gemelos digitales completos o controladores externos.

## 5. Conclusiones del Análisis Teórico

La reutilización de software representa un enfoque clave para el desarrollo de sistemas complejos, especialmente en proyectos de automatización inteligente.  
Aplicando este paradigma en la microred con gemelo digital y Machine Learning, se logra:

- **Reducir el tiempo de desarrollo** al reutilizar librerías y módulos probados.  
- **Aumentar la robustez** del sistema mediante frameworks y componentes estandarizados.  
- **Facilitar la evolución del proyecto**, permitiendo desarrollar variantes (simulación, control real, predicción) bajo una misma base de código.  
- **Promover la colaboración** entre desarrolladores y equipos, al separar el sistema en módulos reutilizables e integrables.

En conclusión, el uso estratégico de la reutilización de software no solo optimiza la eficiencia del proyecto, sino que también lo convierte en una plataforma abierta y escalable para futuras implementaciones en automatización y control inteligente.
