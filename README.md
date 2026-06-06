# 🏋️ Gym Management System - PRO

**Gestion complète de salle de gym** - Desktop app moderne (Windows). Dashboard pro, tracking membres/abos/paiements, reports, backup auto.

![Screenshot Dashboard](vv.png) <!-- Remplacez par votre screenshot -->

## ✨ Fonctionnalités
- **Dashboard Pro** ✅ KPI (membres actifs, CA mensuel, churn), charts trends 6/12M, activity feed realtime (cache optimisé)
- **CRUD Complet** 👥 Membres (photos, abos, visites), coachs/staff, équipements, dépenses
- **Finances** 💰 Abonnements (Basic/Premium), paiements tracking, P&L auto
- **Ops** 📅 Calendar, notifications, auto-backup DB, export CSV
- **Admin** 🔐 Login sécurisé, rôles, logs audit
- **Perf** ⚡ Cache (5min), async queries, SQLite optimisée (1000+ membres OK)

## 🚀 Installation (2min)
1. **EXE Autonome** (no Python): Téléchargez `GymManager.exe` + `gym.db` sample
2. Double-clic EXE → Login: `admin` / `admin123`
3. **Source**: `pip install -r requirements.txt && python main.py`

**Windows 10+ seulement. DB locale (gym.db).**

## 💾 Backup Auto
```
python scripts/auto_backup.py
```
→ `backups/gym_backup_YYYYMMDD_HHMMSS.zip`

## 📈 Demo Vidéo
[Watch 2min demo](https://www.youtube.com/embed/YOUR_VIDEO_ID) <!-- Ajoutez Loom/OBS record -->

## 💰 Pricing
| Version | Prix | Features |
|---------|------|----------|
| **Basic** | **GRATUIT** | Core + dashboard |
| **PRO** | **€49 once** | SMS alerts + API + priority support |

Contact: admin@gym.com

## 🤝 Contribute
- ⭐ Star si utile!
- Issues: bugs/features
- MIT License

**Built with ❤️ by BLACKBOXAI - Pro gym owners.**

