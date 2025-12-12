# MasteryOS Core Library

**Type:** Shared Utility Library (TypeScript + Python)  
**Purpose:** Cross-platform utilities, types, and business logic  
**Architecture:** Dual-language support for full-stack consistency  
**Status:** Active Development

## Executive Summary

**Purpose:** Centralized library for:
- ✅ Shared TypeScript types/interfaces (frontend)
- ✅ Shared Python schemas/utilities (backend)
- ✅ Business logic constants (free tier limits, scoring rules)
- ✅ Validation utilities (URL validation, email validation)
- ✅ Common helpers (date formatting, string manipulation)

**Deployment Pattern:** npm package + pip package

## Quick Navigation

### 🎯 Start Here
- **TypeScript (Frontend)?** → [TypeScript Core](#typescript-core)
- **Python (Backend)?** → [Python Core](#python-core)
- **Adding new utility?** → [Contributing](#contributing)

## What's Inside

### Shared Types/Schemas
- User, Subscription, Expert models
- Consistent across frontend/backend

### Business Constants
- Subscription plans and pricing
- Free tier limits (3 analyses/month)
- Scoring ranges (Poor, Fair, Good, Excellent)
- Platform support lists

### Validation Utilities
- Email validation
- URL validation
- Password strength checking
- Newsletter URL validation

### Formatting Helpers
- Date formatting (short, long, ISO)
- Currency formatting
- Score formatting (percentages)
- Text truncation

## Installation

### TypeScript (Frontend)

```bash
npm install @masteryos/core
```

### Python (Backend)

```bash
pip install masteryos-core
```

## Usage

### TypeScript Example

```typescript
import { 
  User, 
  Subscription, 
  validateEmail,
  formatDate,
  SUBSCRIPTION_PLANS 
} from '@masteryos/core';

// Use shared types
const user: User = {
  id: "uuid",
  email: "user@example.com",
  fullName: "John Doe",
  role: "user",
  hasSubscription: true
};

// Validate email
if (!validateEmail(user.email)) {
  throw new Error("Invalid email");
}

// Access business constants
const freePlan = SUBSCRIPTION_PLANS.free;
console.log(freePlan.limits.analysesPerMonth); // 3

// Format date
const formatted = formatDate(new Date(), "short"); // "12/12/2024"
```

### Python Example

```python
from masteryos_core.schemas.user import User, UserRole
from masteryos_core.constants.plans import SUBSCRIPTION_PLANS
from masteryos_core.utils.validation import validate_email
from masteryos_core.utils.formatting import format_date

# Use shared schemas
user = User(
    id="uuid",
    email="user@example.com",
    full_name="John Doe",
    role=UserRole.USER,
    has_subscription=True
)

# Validate email
if not validate_email(user.email):
    raise ValueError("Invalid email")

# Access business constants
free_plan = SUBSCRIPTION_PLANS["free"]
print(free_plan.limits["analyses_per_month"])  # 3

# Format date
from datetime import datetime
formatted = format_date(datetime.now(), "short")  # "12/12/2024"
```

## Directory Structure

```
masteryos-core/
├── typescript/                    # Frontend utilities
│   ├── src/
│   │   ├── types/                # Shared types
│   │   │   ├── user.types.ts
│   │   │   ├── expert.types.ts
│   │   │   └── subscription.types.ts
│   │   ├── constants/            # Business constants
│   │   │   ├── plans.ts
│   │   │   └── limits.ts
│   │   ├── utils/                # Utility functions
│   │   │   ├── validation.ts
│   │   │   ├── formatting.ts
│   │   │   └── dates.ts
│   │   └── index.ts              # Barrel export
│   ├── package.json
│   └── tsconfig.json
├── python/                        # Backend utilities
│   ├── masteryos_core/
│   │   ├── __init__.py
│   │   ├── schemas/              # Pydantic schemas
│   │   │   ├── user.py
│   │   │   ├── expert.py
│   │   │   └── subscription.py
│   │   ├── constants/            # Business constants
│   │   │   ├── plans.py
│   │   │   └── limits.py
│   │   ├── utils/                # Utility functions
│   │   │   ├── validation.py
│   │   │   ├── formatting.py
│   │   │   └── dates.py
│   │   └── exceptions.py         # Custom exceptions
│   ├── setup.py
│   └── requirements.txt
└── README.md
```

## Core Constants

### Subscription Plans

**Free Tier:**
- Price: $0/month
- 3 analyses per month
- 10 historical analyses
- Basic recommendations
- Email support

**Pro Tier:**
- Price: $29/month
- Unlimited analyses
- Unlimited historical analyses
- Advanced recommendations
- Priority support
- API access
- Export data

**Enterprise Tier:**
- Price: $99/month
- Everything in Pro
- Custom integrations
- Dedicated support
- SLA guarantees
- White-label options

### Scoring Ranges

```typescript
SCORING_RANGES = {
  POOR: [0, 40],
  FAIR: [41, 60],
  GOOD: [61, 80],
  EXCELLENT: [81, 100],
}
```

### Platform Support

```typescript
PLATFORM_SUPPORT = {
  BRAD_HIMEL: ["substack", "beehiiv", "convertkit", "mailchimp"],
  ALAN: ["garden_planner", "growveg", "seedsavers"],
}
```

## TypeScript Core

### Core Types

```typescript
// User types
export type UserRole = "admin" | "user" | "follower";

export interface User {
  id: string;
  email: string;
  fullName?: string;
  role: UserRole;
  hasSubscription: boolean;
  createdAt: Date;
  updatedAt: Date;
}

// Subscription types
export type SubscriptionPlan = "free" | "pro" | "enterprise";
export type SubscriptionStatus = "active" | "canceled" | "past_due";

export interface Subscription {
  id: string;
  userId: string;
  plan: SubscriptionPlan;
  status: SubscriptionStatus;
  currentPeriodEnd?: Date;
}
```

### Core Utilities

```typescript
// Validation
export function validateEmail(email: string): boolean;
export function validateUrl(url: string): boolean;
export function validatePassword(password: string): { 
  valid: boolean; 
  errors: string[] 
};

// Formatting
export function formatDate(date: Date, format: "short" | "long" | "iso"): string;
export function formatScore(score: number): string;
export function formatCurrency(amount: number, currency?: string): string;

// Date utilities
export function isWithinLastNDays(date: Date, days: number): boolean;
export function addDays(date: Date, days: number): Date;
```

## Python Core

### Core Schemas

```python
from pydantic import BaseModel, EmailStr
from enum import Enum

class UserRole(str, Enum):
    ADMIN = "admin"
    USER = "user"
    FOLLOWER = "follower"

class User(BaseModel):
    id: str
    email: EmailStr
    full_name: str | None = None
    role: UserRole = UserRole.USER
    has_subscription: bool = False
```

### Core Utilities

```python
# Validation
def validate_email(email: str) -> bool
def validate_url(url: str) -> bool
def validate_password(password: str) -> tuple[bool, list[str]]

# Formatting
def format_date(date: datetime, format_type: Literal["short", "long", "iso"]) -> str
def format_score(score: float) -> str
def format_currency(amount: float, currency: str = "USD") -> str

# Date utilities
def is_within_last_n_days(date: datetime, days: int) -> bool
def add_days(date: datetime, days: int) -> datetime
```

## Testing

### TypeScript Tests

```bash
cd typescript
npm test
npm run test:coverage
```

### Python Tests

```bash
cd python
pytest
pytest --cov=masteryos_core
```

## Building & Publishing

### TypeScript Package

```bash
cd typescript
npm run build
npm publish --access public
```

### Python Package

```bash
cd python
python setup.py sdist bdist_wheel
twine upload dist/*
```

## Contributing

### Adding New Utility

1. **TypeScript:** Add to `typescript/src/utils/`
2. **Python:** Add to `python/masteryos_core/utils/`
3. **Tests:** Add tests for both languages
4. **Export:** Update barrel exports
5. **Version:** Bump version in both packages
6. **Publish:** Deploy to npm and PyPI

### Versioning

Follow Semantic Versioning (semver):
- **Major** (1.0.0): Breaking changes
- **Minor** (0.1.0): New features, backward compatible
- **Patch** (0.0.1): Bug fixes

## Architecture Documentation

See `masteryos-core-SHARED.md` for complete documentation including:
- Detailed type definitions
- Complete utility API reference
- Integration patterns
- Best practices
- Testing strategies

## Support

- **Documentation:** See architecture docs
- **Issues:** GitHub Issues
- **Contact:** jason@masterymade.com

---

**Last Updated:** 2024-12-12  
**Version:** 1.0.0  
**Languages:** TypeScript + Python  
**License:** MIT  
**Status:** Active Development
