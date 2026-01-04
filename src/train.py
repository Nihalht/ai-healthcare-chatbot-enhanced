import json
import pickle
import numpy as np
import nltk
from nltk.stem import WordNetLemmatizer
from collections import Counter
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Dropout, BatchNormalization
from tensorflow.keras.optimizers import Adam
from tensorflow.keras.callbacks import EarlyStopping, ReduceLROnPlateau, ModelCheckpoint, CSVLogger
from sklearn.utils.class_weight import compute_class_weight
import random
import os

# Initialize lemmatizer
lemmatizer = WordNetLemmatizer()

# Download necessary NLTK data
nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('wordnet')
nltk.download('omw-1.4') # specific for some lemmatization

# Load intents
import os
try:
    data_file = open('data/intents.json').read()
except FileNotFoundError:
    data_file = open('../data/intents.json').read()
    
intents = json.loads(data_file)

words = []
classes = []
documents = []
ignore_words = ['?', '!', '.', ',']

# Preprocess data
for intent in intents['intents']:
    for pattern in intent['patterns']:
        # Tokenize each word
        w = nltk.word_tokenize(pattern)
        words.extend(w)
        # Add to documents
        documents.append((w, intent['tag']))
        # Add to classes
        if intent['tag'] not in classes:
            classes.append(intent['tag'])

# Lemmatize and lower each word and remove duplicates
words = [lemmatizer.lemmatize(w.lower()) for w in words if w not in ignore_words]
words = sorted(list(set(words)))

# Sort classes
classes = sorted(list(set(classes)))

print(f"{len(documents)} documents")
print(f"{len(classes)} classes")
print(f"{len(words)} unique lemmatized words")

# Save artifacts to src/ directory if running from root, or current if running from src
output_dir = 'src/' if os.path.exists('src') else ''
pickle.dump(words, open(f'{output_dir}words.pkl', 'wb'))
pickle.dump(classes, open(f'{output_dir}classes.pkl', 'wb'))

# Create training data with improved preprocessing
training = []
output_empty = [0] * len(classes)

# Count class distribution for balancing
class_counts = Counter([doc[1] for doc in documents])
print(f"\nClass distribution (top 10):")
for cls, count in class_counts.most_common(10):
    print(f"  {cls}: {count} samples")

for doc in documents:
    bag = []
    pattern_words = doc[0]
    # Enhanced preprocessing: lemmatize and normalize
    pattern_words = [lemmatizer.lemmatize(word.lower()) for word in pattern_words if word.lower() not in ignore_words]
    
    # Create bag of words with better representation
    for w in words:
        bag.append(1) if w in pattern_words else bag.append(0)
    
    output_row = list(output_empty)
    output_row[classes.index(doc[1])] = 1
    
    training.append([bag, output_row])

# Shuffle and convert to array
random.shuffle(training)
training = np.array(training, dtype=object)

# Create train and test lists
train_x = list(training[:, 0])
train_y = list(training[:, 1])

# Convert to numpy arrays for better performance
train_x_array = np.array(train_x, dtype=np.float32)
train_y_array = np.array(train_y, dtype=np.float32)

# Calculate class weights for imbalanced data
y_integers = np.argmax(train_y_array, axis=1)
class_weights = compute_class_weight('balanced', classes=np.unique(y_integers), y=y_integers)
class_weight_dict = dict(enumerate(class_weights))

print(f"\nTraining data created")
print(f"Training samples: {len(train_x_array)}")
print(f"Feature dimensions: {len(train_x_array[0])}")
print(f"Number of classes: {len(classes)}")

# Build enhanced model with deeper architecture for better accuracy
model = Sequential()
# Input layer with larger capacity
model.add(Dense(512, input_shape=(len(train_x_array[0]),), activation='relu'))
model.add(BatchNormalization())
model.add(Dropout(0.6))
# Hidden layers with progressive reduction
model.add(Dense(256, activation='relu'))
model.add(BatchNormalization())
model.add(Dropout(0.5))
model.add(Dense(128, activation='relu'))
model.add(BatchNormalization())
model.add(Dropout(0.4))
model.add(Dense(64, activation='relu'))
model.add(BatchNormalization())
model.add(Dropout(0.3))
model.add(Dense(32, activation='relu'))
model.add(Dropout(0.2))
# Output layer
model.add(Dense(len(train_y_array[0]), activation='softmax'))

# Compile model with optimized Adam optimizer
adam = Adam(learning_rate=0.0005, beta_1=0.9, beta_2=0.999, epsilon=1e-8, amsgrad=False)
model.compile(
    loss='categorical_crossentropy', 
    optimizer=adam, 
    metrics=['accuracy']  # Track accuracy
)

# Print model summary
print("\nModel Architecture:")
model.summary()

# Setup callbacks for better training
early_stopping = EarlyStopping(
    monitor='val_loss',
    patience=20,
    restore_best_weights=True,
    verbose=1
)

reduce_lr = ReduceLROnPlateau(
    monitor='val_loss',
    factor=0.5,
    patience=10,
    min_lr=0.00001,
    verbose=1
)

model_checkpoint = ModelCheckpoint(
    f'{output_dir}chatbot_model_best.h5',
    monitor='val_accuracy',
    save_best_only=True,
    verbose=1,
    mode='max'
)

# CSV logger for training history
csv_logger = CSVLogger(f'{output_dir}training_log.csv', append=False)

# Train model with validation split, class weights, and callbacks
print("\nStarting training with enhanced configuration...")
print(f"Using class weights for balanced training")
print(f"Batch size: 16 (optimized for larger dataset)")
print(f"Learning rate: 0.0005 (with adaptive reduction)")

hist = model.fit(
    train_x_array, 
    train_y_array, 
    epochs=1000,  # More epochs with early stopping protection
    batch_size=16,  # Larger batch size for stability with large dataset
    validation_split=0.15,  # 15% validation split (more data for training)
    class_weight=class_weight_dict,  # Handle imbalanced classes
    callbacks=[early_stopping, reduce_lr, model_checkpoint, csv_logger],
    verbose=1,
    shuffle=True  # Shuffle each epoch
)

# Save final model
model.save(f'{output_dir}chatbot_model.h5')

# Print comprehensive training results
print("\n" + "="*60)
print("TRAINING COMPLETED!")
print("="*60)
print(f"Total epochs trained: {len(hist.history['accuracy'])}")
print(f"\nFinal Metrics:")
print(f"  Training Accuracy: {hist.history['accuracy'][-1]:.4f} ({hist.history['accuracy'][-1]*100:.2f}%)")
if 'val_accuracy' in hist.history:
    print(f"  Validation Accuracy: {hist.history['val_accuracy'][-1]:.4f} ({hist.history['val_accuracy'][-1]*100:.2f}%)")
    best_val_acc = max(hist.history['val_accuracy'])
    best_epoch = hist.history['val_accuracy'].index(best_val_acc) + 1
    print(f"  Best Validation Accuracy: {best_val_acc:.4f} ({best_val_acc*100:.2f}%) at epoch {best_epoch}")
print(f"\nFinal Loss:")
print(f"  Training Loss: {hist.history['loss'][-1]:.4f}")
if 'val_loss' in hist.history:
    print(f"  Validation Loss: {hist.history['val_loss'][-1]:.4f}")
    best_val_loss = min(hist.history['val_loss'])
    print(f"  Best Validation Loss: {best_val_loss:.4f}")
print("\nModel files saved:")
print(f"  - {output_dir}chatbot_model.h5 (final model)")
print(f"  - {output_dir}chatbot_model_best.h5 (best validation model)")
print(f"  - {output_dir}training_log.csv (training history)")
print("="*60)
