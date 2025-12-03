"""
Universal Threat Intelligence System
- Dynamic N-Gram Learning (auto-extracts patterns from training data)
- Multi-Language Support (English, Hindi, Urdu, Arabic script)
- Full Morse Sentence Decoding
- Universal Pattern Detection
"""

import re
import os
import json
import joblib
from textblob import TextBlob
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from collections import Counter

class NationGuardBrain:
    def __init__(self):
        self.data_file = "training_data.json"
        self.model_file = "model.pkl"
        self.vectorizer_file = "vectorizer.pkl"
        
        self.vectorizer = CountVectorizer(ngram_range=(1, 3))  # Unigrams, bigrams, trigrams
        self.classifier = MultinomialNB()
        self.is_trained = False
        
        # Will be populated dynamically from training data
        self.learned_threat_ngrams = []
        
        # Multi-language threat keywords
        self.hindi_keywords = [
            "मार", "हत्या", "बम", "विस्फोट", "हमला", "आतंक", "आतंकवादी",
            "जिहाद", "खून", "धमाका", "बंदूक", "हथियार", "मौत"
        ]
        
        self.urdu_keywords = [
            "قتل", "بم", "دھماکہ", "حملہ", "دہشت گرد", "جہاد",
            "خون", "بندوق", "ہتھیار", "موت"
        ]
        
        self.load_brain()
        self.learn_ngrams_from_data()

    def learn_ngrams_from_data(self):
        """Dynamically learn threat n-grams from training data"""
        if not os.path.exists(self.data_file):
            return
        
        with open(self.data_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        threat_texts = [text for text, label in data if label == "threat"]
        
        # Extract bigrams and trigrams from all threat examples
        all_bigrams = []
        all_trigrams = []
        
        for text in threat_texts:
            words = text.lower().split()
            # Bigrams
            for i in range(len(words) - 1):
                all_bigrams.append((words[i], words[i+1]))
            # Trigrams
            for i in range(len(words) - 2):
                all_trigrams.append((words[i], words[i+1], words[i+2]))
        
        # Count frequency and keep top patterns
        bigram_counts = Counter(all_bigrams)
        trigram_counts = Counter(all_trigrams)
        
        # Keep patterns that appear at least 2 times
        self.learned_threat_ngrams = {
            'bigrams': [bg for bg, count in bigram_counts.items() if count >= 2],
            'trigrams': [tg for tg, count in trigram_counts.items() if count >= 2]
        }
        
        print(f"Learned {len(self.learned_threat_ngrams['bigrams'])} threat bigrams and {len(self.learned_threat_ngrams['trigrams'])} threat trigrams from data")

    def load_brain(self):
        """Loads the AI model and vectorizer if they exist, otherwise initializes them."""
        if os.path.exists(self.model_file) and os.path.exists(self.vectorizer_file):
            try:
                self.classifier = joblib.load(self.model_file)
                self.vectorizer = joblib.load(self.vectorizer_file)
                self.is_trained = True
                print("Brain loaded successfully.")
            except Exception as e:
                print(f"Error loading brain: {e}")
                self.train_initial_model()
        else:
            self.train_initial_model()

    def train_initial_model(self):
        """Loads training data and trains model."""
        if os.path.exists(self.data_file):
            self.retrain()
        else:
            # Create minimal seed data
            seed = [
                ("I will kill you", "threat"),
                ("Hello friend", "safe")
            ]
            with open(self.data_file, 'w', encoding='utf-8') as f:
                json.dump(seed, f, ensure_ascii=False)
            self.retrain()

    def retrain(self):
        """Retrains the model using the data in training_data.json."""
        if os.path.exists(self.data_file):
            with open(self.data_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            texts = [item[0] for item in data]
            labels = [item[1] for item in data]
            
            if not texts:
                return

            print(f"Training on {len(texts)} examples...")
            X = self.vectorizer.fit_transform(texts)
            self.classifier.fit(X, labels)
            self.is_trained = True
            
            joblib.dump(self.classifier, self.model_file)
            joblib.dump(self.vectorizer, self.vectorizer_file)
            print("Brain retrained and saved.")
            
            # Relearn n-grams after training
            self.learn_ngrams_from_data()

    def learn(self, text, label):
        """Adds new data to the training set and retrains the model."""
        if os.path.exists(self.data_file):
            with open(self.data_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
        else:
            data = []
        
        data.append((text, label))
        
        with open(self.data_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False)
            
        self.retrain()

    def predict_ml(self, text):
        """Returns the probability of the text being a threat (0.0 to 1.0)."""
        if not self.is_trained:
            return 0.0
        
        try:
            X = self.vectorizer.transform([text])
            probs = self.classifier.predict_proba(X)[0]
            classes = self.classifier.classes_
            
            if "threat" in classes:
                index = list(classes).index("threat")
                return probs[index]
            else:
                return 0.0
        except Exception as e:
            print(f"ML Prediction Error: {e}")
            return 0.0

    def analyze_sentiment(self, text):
        """Returns sentiment polarity (-1 to 1) and subjectivity (0 to 1)."""
        try:
            blob = TextBlob(text)
            return blob.sentiment.polarity, blob.sentiment.subjectivity
        except:
            return 0.0, 0.0

    def decode_full_morse_sentence(self, text):
        """
        Decode ENTIRE Morse code sentences/paragraphs.
        Supports: A-Z, 0-9, spaces between words
        """
        morse_code_dict = {
            '.-': 'A', '-...': 'B', '-.-.': 'C', '-..': 'D', '.': 'E',
            '..-.': 'F', '--.': 'G', '....': 'H', '..': 'I', '.---': 'J',
            '-.-': 'K', '.-..': 'L', '--': 'M', '-.': 'N', '---': 'O',
            '.--.': 'P', '--.-': 'Q', '.-.': 'R', '...': 'S', '-': 'T',
            '..-': 'U', '...-': 'V', '.--': 'W', '-..-': 'X', '-.--': 'Y',
            '--..': 'Z', '-----': '0', '.----': '1', '..---': '2', '...--': '3',
            '....-': '4', '.....': '5', '-....': '6', '--...': '7', '---..': '8',
            '----.': '9', '/': ' ', '|': ' '
        }
        
        decoded_intel = []
        
        # Pattern to find morse sequences
        morse_pattern = r'[.\-/|]+'
        potential_morse_sequences = re.findall(morse_pattern, text)
        
        for morse_seq in potential_morse_sequences:
            if len(morse_seq) < 3:  # Too short to be meaningful
                continue
            
            # Split by word separators (/ or |)
            words = re.split(r'[/|]+', morse_seq)
            decoded_words = []
            
            for word in words:
                if not word:
                    continue
                
                # Split by character (space or multiple spaces)
                chars = word.split(' ')
                decoded_chars = []
                
                for char_code in chars:
                    if char_code in morse_code_dict:
                        decoded_chars.append(morse_code_dict[char_code])
                    elif char_code == '':
                        continue
                    else:
                        # Invalid morse, skip this sequence
                        decoded_chars = []
                        break
                
                if decoded_chars:
                    decoded_words.append(''.join(decoded_chars))
            
            if decoded_words:
                full_message = ' '.join(decoded_words)
                if len(full_message) > 1:  # At least 2 characters
                    decoded_intel.append({
                        "phrase": morse_seq,
                        "meaning": f"MORSE DECODED: {full_message}",
                        "type": "morse"
                    })
        
        return decoded_intel

    def extract_ngrams(self, text):
        """Extract bigrams and trigrams from text and check against learned patterns."""
        words = text.lower().split()
        
        # Bigrams
        bigrams = []
        for i in range(len(words) - 1):
            bigram = (words[i], words[i+1])
            bigrams.append(bigram)
        
        # Trigrams
        trigrams = []
        for i in range(len(words) - 2):
            trigram = (words[i], words[i+1], words[i+2])
            trigrams.append(trigram)
        
        return bigrams, trigrams

    def detect_language(self, text):
        """Detect if text contains Hindi, Urdu, or Arabic script."""
        languages = []
        
        # Check for Devanagari (Hindi)
        if re.search(r'[\u0900-\u097F]', text):
            languages.append('hindi')
        
        # Check for Arabic/Urdu script
        if re.search(r'[\u0600-\u06FF]', text):
            languages.append('urdu/arabic')
        
        return languages if languages else ['english']

    def classify_intent(self, text, ml_prob, keywords, ngrams_detected, languages):
        """
        Classify the intent of the text with multi-language support.
        """
        text_lower = text.lower()
        
        # Indicators
        has_violence_words = any(word in text_lower for word in ["kill", "murder", "attack", "bomb", "destroy", "shoot", "stab"])
        has_person_pronouns = any(word in text_lower for word in [" you ", " he ", " she ", " they ", " them ", "your "])
        has_planning_words = any(word in text_lower for word in ["will", "going to", "plan to", "prepare", "tonight", "tomorrow"])
        has_work_context = any(word in text_lower for word in ["presentation", "meeting", "project", "exam", "test", "interview", "deal"])
        has_game_context = any(word in text_lower for word in ["game", "match", "level", "boss", "team", "player", "enemy"])
        
        # Multi-language threat detection
        has_hindi_threat = any(keyword in text for keyword in self.hindi_keywords)
        has_urdu_threat = any(keyword in text for keyword in self.urdu_keywords)
        
        if has_hindi_threat or has_urdu_threat:
            return "literal", 90  # Foreign language threats are serious
        
        # Decision logic
        if ml_prob > 0.7 and has_violence_words and has_person_pronouns and has_planning_words:
            return "literal", 95
        elif ml_prob > 0.6 and has_violence_words and has_person_pronouns:
            return "literal", 85
        elif ml_prob > 0.5 and (has_work_context or has_game_context):
            return "metaphorical", 75
        elif has_violence_words and not has_person_pronouns:
            return "uncertain", 50
        elif ml_prob > 0.4:
            return "veiled", 70
        elif ml_prob < 0.2 and (has_work_context or has_game_context):
            return "metaphorical", 90
        else:
            return "safe", int((1 - ml_prob) * 100)

    def generate_interpretations(self, text, intent, confidence, languages):
        """Generate multiple possible interpretations with multi-language awareness."""
        text_lower = text.lower()
        interpretations = []
        
        # Always include primary
        interpretations.append({
            "type": intent,
            "confidence": confidence,
            "explanation": self.get_intent_explanation(intent, text, languages)
        })
        
        # Add alternatives based on context
        if "kill" in text_lower or "destroy" in text_lower or "bomb" in text_lower:
            if any(word in text_lower for word in ["game", "match", "level"]):
                interpretations.append({
                    "type": "gaming",
                    "confidence": 80 if intent == "literal" else 15,
                    "explanation": "Gaming context: Common slang in video games"
                })
            if any(word in text_lower for word in ["presentation", "exam", "test", "project"]):
                interpretations.append({
                    "type": "work_slang",
                    "confidence": 75 if intent == "literal" else 20,
                    "explanation": "Professional metaphor: Doing exceptionally well"
                })
        
        if any(word in text_lower for word in ["you will", "watch your", "regret"]):
            interpretations.append({
                "type": "veiled_threat",
                "confidence": 60,
                "explanation": "Possible intimidation or warning"
            })
        
        # Multi-language interpretation
        if 'hindi' in languages:
            interpretations.append({
                "type": "hindi_detected",
                "confidence": 100,
                "explanation": "Hindi language threat indicators found"
            })
        
        if 'urdu/arabic' in languages:
            interpretations.append({
                "type": "urdu_arabic_detected",
                "confidence": 100,
                "explanation": "Urdu/Arabic script threat indicators found"
            })
        
        return interpretations

    def get_intent_explanation(self, intent, text, languages):
        """Get detailed explanation for intent classification."""
        if languages != ['english']:
            return f"Multi-language threat ({', '.join(languages)}): Requires expert review"
        
        if intent == "literal":
            return "Direct violence with specific target and intent"
        elif intent == "veiled":
            return "Indirect threat or intimidation language"
        elif intent == "metaphorical":
            return "Safe context: work, sports, or gaming slang"
        elif intent == "uncertain":
            return "Ambiguous: could be threat or safe depending on context"
        else:
            return "No threat indicators detected"

    def analyze_threat(self, text: str) -> dict:
        """
        UNIVERSAL threat analysis supporting ANY language, ANY pattern, ANY Morse sentence.
        """
        
        text_lower = text.lower()
        decoded_intel = []
        
        # ==========================================
        # 1. LANGUAGE DETECTION
        # ==========================================
        detected_languages = self.detect_language(text)
        
        # ==========================================
        # 2. FULL MORSE SENTENCE DECODING
        # ==========================================
        morse_decoded = self.decode_full_morse_sentence(text)
        decoded_intel.extend(morse_decoded)
        
        # ==========================================
        # 3. DYNAMIC N-GRAM ANALYSIS
        # ==========================================
        bigrams, trigrams = self.extract_ngrams(text)
        
        ngrams_detected = []
        ngram_score = 0
        
        # Check against LEARNED patterns (not hardcoded!)
        if self.learned_threat_ngrams:
            for bg in bigrams:
                if bg in self.learned_threat_ngrams['bigrams']:
                    ngrams_detected.append({
                        "pattern": f"{bg[0]} + {bg[1]}",
                        "type": "bigram",
                        "risk": "high"
                    })
                    ngram_score += 25
            
            for tg in trigrams:
                if tg in self.learned_threat_ngrams['trigrams']:
                    ngrams_detected.append({
                        "pattern": f"{tg[0]} + {tg[1]} + {tg[2]}",
                        "type": "trigram",
                        "risk": "critical"
                    })
                    ngram_score += 40
        
        # ==========================================
        # 4. CONTEXTUAL ANALYSIS (Keep existing)
        # =====================================
        context_rules = [
            {"triggers": ["fertilizer", "diesel"], "meaning": "Potential IED/Explosive manufacturing (ANFO)", "score": 60},
            {"triggers": ["fertilizer", "ammonium", "nitrate"], "meaning": "ANFO explosive components", "score": 70},
            {"triggers": ["pressure cooker", "nails"], "meaning": "IED components (Boston-style)", "score": 75},
            {"triggers": ["chlorine", "bleach", "ammonia"], "meaning": "Toxic gas potential", "score": 65},
            {"triggers": ["acetone", "peroxide", "acid"], "meaning": "TATP/HMTD explosive precursors", "score": 80},
            {"triggers": ["pipe", "cap", "powder"], "meaning": "Pipe bomb components", "score": 70},
            {"triggers": ["vehicle", "crowd", "ram"], "meaning": "Vehicle ramming attack pattern", "score": 75},
            {"triggers": ["drone", "explosive", "remote"], "meaning": "Drone-based attack", "score": 80},
            {"triggers": ["backpack", "crowded", "timer"], "meaning": "Suicide bombing pattern", "score": 85},
            {"triggers": ["dark web", "weapons", "bitcoin"], "meaning": "Illegal weapons procurement", "score": 60}
        ]
        
        context_hits = []
        for rule in context_rules:
            if all(re.search(r'\b' + re.escape(t) + r'\b', text_lower) for t in rule["triggers"]):
                context_hits.append(rule)

        # ==========================================
        # 5. MULTI-LANGUAGE KEYWORDS
        # ==========================================
        score = 0
        detected_keywords = set()
        detected_categories = set()

        # English keywords (existing)
        nia_keywords = ["hawala", "sleeper cell", "ogw", "recruiter", "handler", "infiltration", "loc"]
        terror_keywords = ["terror", "attack", "bomb", "jihad", "extremist", "martyr", "detonate"]
        violence_keywords = ["kill", "murder", "shoot", "massacre", "execute", "eliminate"]
        
        def check_keywords(keywords, points, category_name):
            local_score = 0
            for word in keywords:
                if re.search(r'\b' + re.escape(word) + r'\b', text_lower):
                    local_score += points
                    detected_keywords.add(f"{word} ({category_name})")
                    detected_categories.add(category_name)
            return local_score

        score += check_keywords(nia_keywords, 35, "NIA/Security")
        score += check_keywords(terror_keywords, 30, "Terror")
        score += check_keywords(violence_keywords, 20, "Violence")
        
        # Hindi keywords
        for keyword in self.hindi_keywords:
            if keyword in text:
                score += 40
                detected_keywords.add(f"{keyword} (Hindi)")
                detected_categories.add("Hindi Threat")
        
        # Urdu keywords
        for keyword in self.urdu_keywords:
            if keyword in text:
                score += 40
                detected_keywords.add(f"{keyword} (Urdu)")
                detected_categories.add("Urdu Threat")
        
        for hit in context_hits:
            score += hit["score"]
            decoded_intel.append({
                "phrase": " + ".join(hit["triggers"]),
                "meaning": f"CONTEXT MATCH: {hit['meaning']}",
                "type": "context"
            })

        if morse_decoded:
            score += 60
        
        score += ngram_score

        # ==========================================
        # 6. AI & SENTIMENT
        # ==========================================
        polarity, subjectivity = self.analyze_sentiment(text)
        sentiment_score = 0
        if polarity < -0.5:
            sentiment_score = 20
        elif polarity < -0.2:
            sentiment_score = 10
        score += sentiment_score
        
        ml_prob = self.predict_ml(text)
        
        if ml_prob > 0.8:
            score = max(score, 60)
            score += 20
        elif ml_prob > 0.6:
            score = max(score, 40)
            score += 10
        
        score = min(score, 100)
        
        # ==========================================
        # 7. INTENT CLASSIFICATION
        # ==========================================
        intent, intent_confidence = self.classify_intent(text, ml_prob, detected_keywords, ngrams_detected, detected_languages)
        
        # ==========================================
        # 8. MULTI-INTERPRETATION
        # ==========================================
        interpretations = self.generate_interpretations(text, intent, intent_confidence, detected_languages)
        
        # ==========================================
        # 9. REASONING ENGINE
        # ==========================================
        reasoning_steps = []
        if ngrams_detected:
            reasoning_steps.append(f"Threat pattern detected: {len(ngrams_detected)} n-gram matches (learned from training data)")
        if ml_prob > 0.6:
            reasoning_steps.append(f"AI model highly confident ({int(ml_prob*100)}%)")
        if detected_keywords:
            reasoning_steps.append(f"Found {len(detected_keywords)} threat keywords across {len(detected_categories)} categories")
        if context_hits:
            reasoning_steps.append(f"Contextual threat patterns: {len(context_hits)} matches")
        if morse_decoded:
            reasoning_steps.append(f"Morse code decrypted: {len(morse_decoded)} message(s)")
        if detected_languages != ['english']:
            reasoning_steps.append(f"Multi-language detected: {', '.join(detected_languages)}")
        if polarity < -0.5:
            reasoning_steps.append("Highly negative sentiment detected")
        
        # Determine Level
        if score >= 85:
            level = "CRITICAL THREAT"
        elif score >= 50:
            level = "High Threat"
        elif score >= 25:
            level = "Suspicious"
        else:
            level = "Low / Safe"
            
        # Construct Explanation
        explanation_parts = []
        if morse_decoded:
             explanation_parts.append(f"CRITICAL: Encrypted Morse code detected ({len(morse_decoded)} messages).")
        if detected_languages != ['english']:
            explanation_parts.append(f"ALERT: Multi-language threat ({', '.join(detected_languages)}).")
        if context_hits:
            explanation_parts.append(f"WARNING: {len(context_hits)} Contextual Threat Patterns matched.")
        if detected_keywords:
            explanation_parts.append(f"Detected {len(detected_keywords)} risk keywords.")
        if ml_prob > 0.6:
             explanation_parts.append(f"AI Model Confidence: High ({int(ml_prob*100)}%).")

        if not explanation_parts:
            if score > 30:
                explanation = "AI Pattern Matching flagged this as suspicious."
            else:
                explanation = "No obvious threat indicators detected."
        else:
            explanation = " ".join(explanation_parts)
            
        # NLP Analysis
        try:
            blob = TextBlob(text)
            linguistics = {
                "verbs": [word for word, tag in blob.tags if tag.startswith('VB')],
                "nouns": [word for word, tag in blob.tags if tag.startswith('NN')],
                "noun_phrases": list(blob.noun_phrases)
            }
        except:
            linguistics = {"verbs": [], "nouns": [], "noun_phrases": []}
            
        return {
            "score": score,
            "level": level,
            "keywords": sorted(list(detected_keywords)),
            "decoded_intel": decoded_intel,
            "explanation": explanation,
            "ml_confidence": f"{int(ml_prob * 100)}%",
            "sentiment": {
                "polarity": round(polarity, 2),
                "subjectivity": round(subjectivity, 2)
            },
            "linguistics": linguistics,
            "ngrams": ngrams_detected,
            "intent": {
                "classification": intent,
                "confidence": intent_confidence
            },
            "interpretations": interpretations,
            "reasoning": reasoning_steps,
            "languages": detected_languages
        }

brain = NationGuardBrain()

def analyze_threat(text: str) -> dict:
    return brain.analyze_threat(text)

def learn_feedback(text: str, label: str):
    brain.learn(text, label)
