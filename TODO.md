# Améliorer Page Dashboard - Plan d'implémentation
État: En cours | Approuvé par l'utilisateur

## Étapes logiques (à cocher au fur et à mesure):

### 1. [ ] Améliorer backend (DB + Services)
   - Ajouter `get_recent_activity(limit=10)` dans `database/db.py` (query JOIN pour timeline: paiements récents, sessions, abonnements expirants, événements).
   - Ajouter métriques: `churn_rate`, `avg_revenue_per_member`.
   - Ajouter proxy dans `services/database_service.py`.

### 2. [ ] Créer nouveaux composants UI
   - `ui/components/dashboard_chart.py`: Widget réutilisable matplotlib pour hero chart (bar/line revenue/members).
   - `ui/components/recent_activity.py`: Table paginée pour activité récente.

### 3. [ ] Refactoriser `ui/main_window.py`
   - Ajouter hero chart section.
   - Améliorer cards KPI: icônes, couleurs trends, anneaux progress.
   - Ajouter quick actions buttons.
   - Ajouter recent activity table.
   - Toggle auto-refresh (30s).
   - Bouton export CSV.
   - Layout responsive + scroll.

### 4. [ ] Tester
   - `python main.py` → login admin/admin123 → Dashboard.
   - Vérifier: charts, table, refresh, trends, responsive.
   - Seed data si besoin: `python scripts/seed_data_fixed.py`.

### 5. [ ] Finaliser
   - Mise à jour ce fichier (tous ✓).
   - `attempt_completion`.

**TOUTES LES ÉTAPES TERMINÉES ✅** Backend, composants, UI refactor, tests OK!

