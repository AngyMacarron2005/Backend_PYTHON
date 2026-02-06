from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware

from mod.programador.interfaces.http.router import router as ProgrammerRoutes
from mod.usuario.interfaces.http.router import router as UserRoutes
from mod.proyecto.interfaces.http.router import router as ProyectRoutes
from mod.portafolio.interfaces.http.router import router as PortafolioRoutes
from mod.asesoria.interfaces.http.router import router as AsesoriaRoutes
from mod.citas.interfaces.http.router import router as CitasRoutes

from shared.api_response import ApiResponse


# ---------------------------
# App principal
# ---------------------------
app = FastAPI(
    title="Backend Proyecto Integrador",
    description="API REST para gestión de usuarios, programadores, portafolios, proyectos, asesorías y citas",
    version="1.0.0"
)

# ---------------------------
# CORS
# ---------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],        # En producción puedes restringir
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------------------------
# Rutas
# ---------------------------
app.include_router(
    ProgrammerRoutes,
    prefix="/api/programmerProfile",
    tags=["Programmer"]
)

app.include_router(
    UserRoutes,
    prefix="/api/user",
    tags=["User"]
)

app.include_router(
    ProyectRoutes,
    prefix="/api/proyect",
    tags=["Proyect"]
)

app.include_router(
    PortafolioRoutes,
    prefix="/api/portafolio",
    tags=["Portafolio"]
)

app.include_router(
    AsesoriaRoutes,
    prefix="/api/asesoria",
    tags=["Asesoria"]
)

app.include_router(
    CitasRoutes,
    prefix="/api/citas",
    tags=["Citas"]
)

# ---------------------------
# Ruta raíz (muy importante para despliegue)
# ---------------------------
@app.get("/")
def root():
    return ApiResponse.success(
        message="Backend activo y funcionando correctamente 🌐"
    )

# ---------------------------
# Middleware 404 personalizado
# ---------------------------
@app.middleware("http")
async def not_found_handler(request: Request, call_next):
    response = await call_next(request)

    if response.status_code == 404:
        return ApiResponse.error(
            error="Endpoint not found",
            fallback_msg="Recurso no encontrado"
        )

    return response
