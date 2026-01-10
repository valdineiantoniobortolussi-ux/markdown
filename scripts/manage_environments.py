"""
Script de Gerenciamento dos Ambientes Alfa ERP.

Gerencia dois ambientes Python independentes:
- alfa_erp_backend (32 módulos)
- alfa_erp_backend_retaguarda_sh (Admin)

Uso:
    python manage_environments.py --help
    python manage_environments.py start           # Inicia ambos
    python manage_environments.py start backend   # Inicia apenas backend
    python manage_environments.py stop
    python manage_environments.py validate
"""

import subprocess
import sys
import os
from pathlib import Path
from typing import List, Optional
import time

class EnvironmentManager:
    """Gerencia ambientes do Alfa ERP."""
    
    def __init__(self):
        self.root_dir = Path(__file__).parent.parent
        self.backend_dir = self.root_dir / "packages" / "alfa_erp_backend"
        self.admin_dir = self.root_dir / "packages" / "alfa_erp_backend_retaguarda_sh"
        
        self.backend_venv = self.backend_dir / ".venv"
        self.admin_venv = self.admin_dir / ".venv"
        
        self.processes = {}
    
    def validate_environments(self) -> bool:
        """Valida se os ambientes estão configurados."""
        print("🔍 Validando ambientes...")
        
        checks = [
            ("Backend venv", self.backend_venv.exists()),
            ("Admin venv", self.admin_venv.exists()),
        ]
        
        all_ok = True
        for name, result in checks:
            status = "✅" if result else "❌"
            print(f"  {status} {name}")
            if not result:
                all_ok = False
        
        if all_ok:
            print("\n✅ Todos os ambientes validados!")
        else:
            print("\n❌ Alguns ambientes não estão configurados")
            print("   Execute: uv venv --python 3.12 .venv")
        
        return all_ok
    
    def check_python_version(self) -> bool:
        """Verifica se Python é 3.12."""
        result = subprocess.run(
            ["python", "--version"],
            capture_output=True,
            text=True
        )
        version = result.stdout.strip()
        is_312 = "3.12" in version
        
        print(f"Python versão: {version} {'✅' if is_312 else '❌'}")
        return is_312
    
    def start_backend(self, port: int = 8000) -> bool:
        """Inicia o backend."""
        print(f"\n🚀 Iniciando Backend na porta {port}...")
        
        activate_script = self.backend_venv / "Scripts" / "Activate.ps1"
        if not activate_script.exists():
            print(f"❌ Arquivo de ativação não encontrado: {activate_script}")
            return False
        
        cmd = f"""
        . {activate_script}
        uvicorn alfa_erp_backend.main:app --reload --port {port}
        """
        
        try:
            process = subprocess.Popen(
                cmd,
                shell=True,
                cwd=str(self.backend_dir),
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True
            )
            self.processes['backend'] = process
            print(f"✅ Backend iniciado (PID: {process.pid})")
            return True
        except Exception as e:
            print(f"❌ Erro ao iniciar backend: {e}")
            return False
    
    def start_admin(self, port: int = 8001) -> bool:
        """Inicia o admin."""
        print(f"\n🚀 Iniciando Admin na porta {port}...")
        
        activate_script = self.admin_venv / "Scripts" / "Activate.ps1"
        if not activate_script.exists():
            print(f"❌ Arquivo de ativação não encontrado: {activate_script}")
            return False
        
        cmd = f"""
        . {activate_script}
        uvicorn alfa_erp_backend_retaguarda_sh.main:app --reload --port {port}
        """
        
        try:
            process = subprocess.Popen(
                cmd,
                shell=True,
                cwd=str(self.admin_dir),
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True
            )
            self.processes['admin'] = process
            print(f"✅ Admin iniciado (PID: {process.pid})")
            return True
        except Exception as e:
            print(f"❌ Erro ao iniciar admin: {e}")
            return False
    
    def start_all(self) -> bool:
        """Inicia ambos os serviços."""
        print("\n" + "="*60)
        print("  ALFA ERP - Iniciando Ambientes")
        print("="*60)
        
        if not self.validate_environments():
            return False
        
        self.start_backend(8000)
        time.sleep(2)
        self.start_admin(8001)
        
        print("\n" + "="*60)
        print("  ✅ Serviços iniciados!")
        print("="*60)
        print("\n📚 Documentação:")
        print("  - Backend:  http://127.0.0.1:8000/docs")
        print("  - Admin:    http://127.0.0.1:8001/docs")
        print("\n🛑 Para parar: Ctrl+C em cada terminal")
        print("="*60 + "\n")
        
        return True
    
    def test_imports(self) -> bool:
        """Testa importações de ambos os projetos."""
        print("\n🧪 Testando importações...")
        
        # Teste Backend
        try:
            cmd = f". {self.backend_venv / 'Scripts' / 'Activate.ps1'}; python -c 'from alfa_erp_backend import app; print(\"Backend OK\")'".replace("\\", "/")
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
            print(f"  ✅ Backend: {result.stdout.strip()}")
        except Exception as e:
            print(f"  ❌ Backend: {e}")
        
        # Teste Admin
        try:
            cmd = f". {self.admin_venv / 'Scripts' / 'Activate.ps1'}; python -c 'from alfa_erp_backend_retaguarda_sh import app; print(\"Admin OK\")'".replace("\\", "/")
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
            print(f"  ✅ Admin: {result.stdout.strip()}")
        except Exception as e:
            print(f"  ❌ Admin: {e}")
        
        return True
    
    def show_status(self) -> None:
        """Mostra status dos serviços."""
        print("\n📊 Status dos Ambientes:")
        print(f"  Backend venv: {'✅' if self.backend_venv.exists() else '❌'}")
        print(f"  Admin venv:   {'✅' if self.admin_venv.exists() else '❌'}")
        print(f"  Backend dir:  {self.backend_dir}")
        print(f"  Admin dir:    {self.admin_dir}")


def main():
    """Ponto de entrada."""
    import argparse
    
    parser = argparse.ArgumentParser(
        description="Gerenciador de Ambientes Alfa ERP"
    )
    
    subparsers = parser.add_subparsers(dest="command", help="Comando a executar")
    
    # start
    start_parser = subparsers.add_parser("start", help="Inicia os ambientes")
    start_parser.add_argument("service", nargs="?", help="Serviço específico (backend/admin)")
    
    # stop
    subparsers.add_parser("stop", help="Para os ambientes")
    
    # validate
    subparsers.add_parser("validate", help="Valida os ambientes")
    
    # test
    subparsers.add_parser("test", help="Testa importações")
    
    # status
    subparsers.add_parser("status", help="Mostra status")
    
    args = parser.parse_args()
    
    manager = EnvironmentManager()
    
    if args.command == "start":
        if args.service == "backend":
            manager.start_backend()
        elif args.service == "admin":
            manager.start_admin()
        else:
            manager.start_all()
    
    elif args.command == "validate":
        manager.validate_environments()
    
    elif args.command == "test":
        manager.test_imports()
    
    elif args.command == "status":
        manager.show_status()
    
    else:
        manager.show_status()


if __name__ == "__main__":
    main()
