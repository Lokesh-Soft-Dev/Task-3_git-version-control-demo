# Git Workflow Documentation

## Branching Strategy
- `main` - Production-ready code
- `dev` - Development branch
- `feature/*` - Feature development
- `hotfix/*` - Emergency fixes

## Workflow Steps:
1. Create feature branch from `dev`
2. Develop and commit changes
3. Create Pull Request to `dev`
4. Code review and testing
5. Merge to `dev`
6. Deploy to staging
7. Merge `dev` to `main` for production