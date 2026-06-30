# Odoo 19 CRM Training Demo

Proyecto local de Odoo Community 19 para demos, capacitacion y entrevistas centradas en CRM para una empresa de servicios de diseno.

## Objetivo

- Levantar Odoo Community 19 con Docker Compose y PostgreSQL.
- Tener CRM instalado en la base `crm_training_demo`.
- Cargar un modulo pequeno llamado `design_crm_demo` con pipeline, tags, contactos y oportunidades de ejemplo.

## Requisitos

- Docker
- Docker Compose

## Estructura

```text
odoo19_crm_training_demo/
  docker-compose.yml
  .env
  README.md
  .gitignore
  config/
    odoo.conf
  addons/
    design_crm_demo/
      __init__.py
      __manifest__.py
      models/
        __init__.py
        crm_lead.py
      data/
        crm_demo_data.xml
      views/
        crm_lead_views.xml
      security/
        ir.model.access.csv
  scripts/
    start.sh
    stop.sh
    restart.sh
    logs.sh
    reset.sh
    install_crm.sh
    update_demo_module.sh
```

## Puesta en marcha

Desde esta carpeta:

```bash
chmod +x scripts/*.sh
./scripts/start.sh
```

Esto levanta:

- `db` con PostgreSQL 16
- `odoo` con la imagen oficial `odoo:19.0`

Odoo queda disponible en:

```text
http://localhost:8069
```

## Instalar CRM y el modulo demo

```bash
./scripts/install_crm.sh
```

El script:

- arranca PostgreSQL si hace falta
- espera a que PostgreSQL responda
- crea la base `crm_training_demo` si no existe
- instala `crm` y `design_crm_demo`

Base por defecto:

```text
crm_training_demo
```

## Abrir Odoo y ver el pipeline

1. Abre `http://localhost:8069`
2. Entra a la base `crm_training_demo`
3. Inicia sesion con el usuario administrador que hayas configurado en la creacion inicial de la base
4. En el menu de aplicaciones, abre `CRM`
5. Entra en `Pipeline`

Debes ver:

- el pipeline de oportunidades para una agencia de diseno
- tags como `Branding`, `Web Design`, `UX/UI`, `Packaging`, `Retainer`
- oportunidades demo ya cargadas
- la pestana `Design Brief` dentro del formulario de oportunidad

## Comandos utiles

```bash
./scripts/start.sh
./scripts/stop.sh
./scripts/restart.sh
./scripts/logs.sh
./scripts/install_crm.sh
./scripts/update_demo_module.sh
./scripts/reset.sh
```

## Puntos de demo para entrevista

- Un lead u oportunidad entra al CRM y se clasifica por servicio.
- La oportunidad avanza por etapas: `New request`, `Discovery call`, `Needs defined`, `Proposal sent`, `Negotiation`, `Won`, `Lost`.
- Las actividades ayudan a no perder seguimiento.
- Los contactos y empresas centralizan la informacion comercial.
- Los tags permiten clasificar branding, UX/UI, web y retainers.
- `Expected revenue` ayuda a estimar ventas.
- La vista kanban del pipeline ayuda a ver la salud comercial rapidamente.

## Troubleshooting

### El puerto 8069 ya esta en uso

- Libera el puerto o cambia el mapeo en `docker-compose.yml`.
- Si cambias el puerto, abre la nueva URL en el navegador.

### La base no arranca todavia

- Espera unos segundos mas y revisa logs:

```bash
./scripts/logs.sh
```

### El modulo no aparece

- Ejecuta otra vez:

```bash
./scripts/update_demo_module.sh
```

- Si sigue sin verse, reinicia Odoo y actualiza la lista de apps en modo desarrollador.

### Problema con `addons_path`

- Revisa que este montado `./addons:/mnt/extra-addons`.
- Revisa `config/odoo.conf`.

### CRM o los datos demo no salen

- Ejecuta de nuevo `./scripts/install_crm.sh`.
- Verifica que la base activa sea `crm_training_demo`.

## Compatibilidad y supuestos

- Se uso Odoo Community, no Enterprise.
- El tag oficial `odoo:19.0` estaba disponible al validar este proyecto el 30 de junio de 2026.
- `Lost` se carga como una etapa visible del pipeline para la demo. Odoo tambien mantiene su flujo interno de perdida (`won_status`) por separado.
- El modulo evita dependencias extra y solo extiende `crm.lead` con cuatro campos simples para el brief comercial.
