def loadVarFromFile(filepath):
    file = open(filepath, 'rb')
    varFromFile = pickle.load(file)
    file.close()
    return varFromFile