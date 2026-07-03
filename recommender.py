import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class ContentBasedRecommender:
    def __init__(self, dataframe):
        # Prevent SettingWithCopyWarning by explicitly copying the dataframe
        self.df = dataframe.copy().reset_index(drop=True)
        
        # Combine genres and descriptions into a single metadata profile string
        # Added .fillna('') to handle missing or null text fields safely
        self.df['metadata'] = self.df['genres'].fillna('') + " " + self.df['description'].fillna('')
        
        # Initialize TF-IDF Vectorizer and strip out common English stop words
        self.vectorizer = TfidfVectorizer(stop_words='english')
        self.tfidf_matrix = self.vectorizer.fit_transform(self.df['metadata'])
        
        # Calculate the pairwise cosine similarity matrix
        self.similarity_matrix = cosine_similarity(self.tfidf_matrix, self.tfidf_matrix)
        
    def get_recommendations(self, movie_title, top_n=3):
        # Case-insensitive search match
        movie_title_lower = movie_title.lower()
        matching_indices = self.df[self.df['title'].str.lower() == movie_title_lower].index
        
        if matching_indices.empty:
            return None
        
        # Because we used reset_index(drop=True), the index matches the matrix row exactly
        matrix_row_idx = matching_indices[0]
        
        # Fetch the pairwise similarity scores for the chosen movie
        sim_scores = list(enumerate(self.similarity_matrix[matrix_row_idx]))
        
        # Sort movies based on highest similarity score
        sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
        
        # Slice top_n scores (skipping the input movie itself)
        sim_scores = [score for score in sim_scores if score[0] != matrix_row_idx][:top_n]
        
        # Gather the actual dataframe indices of the top matches
        movie_indices = [i[0] for i in sim_scores]
        
        # Return a dictionary format containing the top recommended movie titles and genres
        return self.df.iloc[movie_indices][['title', 'genres']].to_dict(orient='records')


# =====================================================================
# INTERACTIVE EXECUTION BLOCK
# =====================================================================
if __name__ == "__main__":
    # 1. Mock dataset for testing (feel free to replace this with your own pd.read_csv('movies.csv'))
    sample_data = {
        'title': [
            'Baahubali: The Beginning', 
            'Inception', 
            'Interstellar', 
            'The Dark Knight', 
            'Magadheera', 
            'The Matrix'
        ],
        'genres': [
            'Action Fantasy Epic', 
            'Sci-Fi Action Thriller', 
            'Sci-Fi Drama Adventure', 
            'Action Crime Thriller', 
            'Action Fantasy Romance', 
            'Sci-Fi Action Philosophy'
        ],
        'description': [
            'An ancient kingdom conflict where a brave warrior learns his true royal heritage and destiny.',
            'A thief who enters the dreams of others to steal corporate secrets must plant an idea instead.',
            'A team of explorers travel through a wormhole in deep space to find a new home and ensure human survival.',
            'A gritty comic book movie about Batman fighting a psychotic villain known as the Joker in Gotham.',
            'A reincarnated warrior seeks his ancient love from a past kingdom while fighting off old rivals.',
            'A computer hacker learns from mysterious rebels about the true nature of his reality and his role in a war against machines.'
        ]
    }
    
    # 2. Build the DataFrame and initialize the recommender
    df = pd.DataFrame(sample_data)
    recommender = ContentBasedRecommender(df)
    
    print("\n==============================================")
    print("      MOVIE RECOMMENDER SYSTEM INITIALIZED    ")
    print("==============================================")
    print("Available in database: Baahubali: The Beginning, Inception, Interstellar, The Dark Knight, Magadheera, The Matrix\n")
    
    # 3. Request user input safely inside Python execution environment
    user_input = input("Enter a movie name for recommendations: ").strip()
    
    # 4. Fetch results
    results = recommender.get_recommendations(user_input, top_n=2)
    
    # 5. Display recommendations
    print(f"\n--- Recommendations for '{user_input}' ---")
    if results:
        for index, movie in enumerate(results, 1):
            print(f"{index}. Title: {movie['title']} | Genre: {movie['genres']}")
    else:
        print("❌ Movie not found. Please verify spelling, casing details, or match against the database list above.")
    print("==============================================\n")