import csv
with open('job_data.csv') as csvfile:
    data = list(csv.reader(csvfile))
header = data[0]
training_data = data[1:]
S=['0']*(len(header)-1)
G=['?']*(len(header)-1)
print("-- Candidate Elimination Algorithm ---")
for i in range(len(training_data)):
    if training_data[i][-1] == 'Yes':
        for j in range(len(header)-1):
            if S[j] == '0':
                S[j] = training_data[i][j]
            elif S[j] != training_data[i][j]:
                S[j] = '?'
    else:
        for j in range(len(header)-1):
            if training_data[i][j] != S[j]:
                G[j] = S[j]
            else:
                G[j] = '?'
    print(f"After processing training example {i+1}:")
    print("Specific Hypothesis: ", S)
    print("General Hypothesis: ", G)
print("Final Hypotheses after processing training data:")
print("Specific Hypothesis: ", S)
print("General Hypothesis: ", G)
