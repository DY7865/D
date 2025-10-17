from math import log

def cal_shannon_ent(dataset):
    """
    计算熵
    """
    num_entries = len(dataset)
    label_counts = {}
    for featVec in dataset:
        current_label = featVec[-1]
        if current_label not in label_counts.keys():
            label_counts[current_label] = 0
        label_counts[current_label] += 1
        print("计算统计：",label_counts)
    #计算香农熵
    shannon_ent = 0.0
    for key in label_counts:
        prob = float(label_counts[key])/num_entries
        shannon_ent -= prob * log(prob,2)
    return shannon_ent

def create_data_set():
    """
    创建数据集
    """
    data_set = [[1,1,'yes'],
                [1,1,'yes'],
                [1,0,'no'],
                [0,1,'no'],
                [0,1,'no']]
    labels = ['no surfacing','flippers']
    return data_set,labels

def split_data_set(data_set,axis,value):
    """
    按照给定特征划分数据集
    """
    ret_data_set = []
    for feat_vec in data_set:
        if feat_vec[axis] == value:
            reduced_feat_vec = feat_vec[:axis]
            reduced_feat_vec.extend(feat_vec[axis+1:])
            ret_data_set.append(reduced_feat_vec)
            print("划分数据集：",ret_data_set)
    
    return ret_data_set

