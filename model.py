import string
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

def extract_features(password):
    """Convert a password into simple numerical features."""
    return [
        len(password),
        sum(ch.islower() for ch in password),
        sum(ch.isupper() for ch in password),
        sum(ch.isdigit() for ch in password),
        sum(ch in string.punctuation for ch in password),
        len(set(password))
    ]

def build_demo_dataset():
    # Small synthetic teaching dataset. Do not use real personal passwords.
    examples = [
        ("cat", "Weak"), ("hello", "Weak"), ("welcome", "Weak"),
        ("123456", "Weak"), ("password", "Weak"), ("abc123", "Weak"),
        ("ranji", "Weak"), ("qwerty", "Weak"), ("hello123", "Weak"),
        ("India2026", "Medium"), ("Tamil@123", "Medium"),
        ("BlueSky7!", "Medium"), ("College#45", "Medium"),
        ("Mango2025$", "Medium"), ("HappyDay9@", "Medium"),
        ("R@inbow2026!Tree", "Strong"), ("C0ffee!River#82", "Strong"),
        ("Blue_M0on!Garden27", "Strong"), ("T!ger#Cloud84Stone", "Strong"),
        ("K7@pL2!vQ9#sM4", "Strong"), ("N3wYear!Sunrise#58", "Strong"),
        ("Book$Train8!Window", "Strong"), ("P@nda_Cloud73!River", "Strong")
    ]
    X = [extract_features(p) for p, _ in examples]
    y = [label for _, label in examples]
    return X, y

def train_models():
    X, y = build_demo_dataset()
    rf = RandomForestClassifier(n_estimators=120, random_state=42)
    lr = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))
    rf.fit(X, y)
    lr.fit(X, y)
    return {"Random Forest": rf, "Logistic Regression": lr}
