'''************************************************************************* */
/*                                                                           */
/*                                                       :::      ::::::::   */
/*   ft_count_harvest_recursive.py                      :+:      :+:    :+:  */
/*                                                    +:+ +:+         +:+    */
/*   By: habou-ta <habou-ta@student.42warsaw.pl>    +#+  +:+       +#+       */
/*                                                +#+#+#+#+#+   +#+          */
/*   Created: 2026/03/13 19:23:00 by habou-ta          #+#    #+#            */
/*   Updated: 2026/03/13 19:23:00 by habou-ta         ###   ########.fr      */
/*                                                                           */
/* ************************************************************************ '''


def ft_count_harvest_recursive():
    harvest_day = int(input("Days until harvest: "))

    def count_days(day):
        if day > harvest_day:
            print("Harvest time!")
            return
        print(f"Day {day}")
        count_days(day + 1)
    count_days(1)
